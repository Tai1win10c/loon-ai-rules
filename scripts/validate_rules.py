#!/usr/bin/env python3
"""Automated validation, deduplication, circuit-breaker, count-sync, and privacy gate for loon-ai-rules."""

from __future__ import annotations

import argparse
import ipaddress
from pathlib import Path
import re
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_LIST_FILES = (
    "AI-Suite.list",
    "Anthropic-Shared.list",
    "Meta-Suite.list",
    "Apple-Proxy.list",
    "Apple-Direct.list",
    "XiaoHongShu.list",
    "YouTube-Media.list",
    "Instagram-Media.list",
    "Vodafone-DE-WiFiCalling.list",
    "UK-WiFiCalling.list",
)

MUTUALLY_EXCLUSIVE_LISTS = (
    "AI-Suite.list",
    "Anthropic-Shared.list",
    "Meta-Suite.list",
)

ALLOWED_TYPES = frozenset({
    "DOMAIN",
    "DOMAIN-SUFFIX",
    "DOMAIN-WILDCARD",
    "DOMAIN-KEYWORD",
    "USER-AGENT",
    "IP-CIDR",
    "IP-CIDR6",
})

FORBIDDEN_POLICY_TOKENS = frozenset({
    "DIRECT",
    "PROXY",
    "REJECT",
    "REJECT-DROP",
    "REJECT-TINYGIF",
    "IPROYAL-CHAIN",
})

FORBIDDEN_EXACT_OR_SUFFIX_DOMAINS = frozenset({
    # Excluded China-origin AI services
    "trae.ai",
    "traeapi.us",
    "trae-api-sg.mchost.guru",
    "trae-api-us.mchost.guru",
    "dify.ai",
    "udify.app",
    "deepseek.com",
    "moonshot.cn",
    "kimi.ai",
    "kimi.com",
    "doubao.com",
    "qwenlm.ai",
    "zhipuai.cn",
    "chatglm.cn",
    "minimaxi.com",
    # Excluded general search / YouTube split-tunnel pollution
    "www.bing.com",
    "accounts.youtube.com",
    "youtube.com",
})

FORBIDDEN_BROAD_SUFFIXES = frozenset({
    "googleapis.com",
    "googleusercontent.com",
    "gstatic.com",
    "google.com",
    "cloudflare.com",
    "amazonaws.com",
    "azure.com",
    "azureedge.net",
    "azurefd.net",
    "windows.net",
    "blob.core.windows.net",
    "webpubsub.azure.com",
    "sentry.io",
    "datadoghq.com",
    "workers.dev",
    "run.app",
    "fastly.net",
    "fastly-edge.com",
    "akamai.net",
    "akamaized.net",
    "akadns.net",
    "edgekey.net",
    "edgesuite.net",
    "cloudfront.net",
    "jsdelivr.net",
    "github.com",
    "githubusercontent.com",
    "bing.com",
})

APPLE_DIRECT_FORBIDDEN = frozenset({
    "apple.news",
    "applenewsformat.com",
    "apple.comscoreresearch.com",
    "comscoreresearch.com",
    "appledaily.com",
    "appledaily.hk",
    "appledaily.com.tw",
})

DOMAIN_RE = re.compile(
    r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$"
)
REVISION_RE = re.compile(r"^# Revision:\s*(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)\s*$", re.MULTILINE)
FULLWIDTH_RE = re.compile(r"[，。；：！？（）【】「」『』、“”‘’]")

SECRET_PATTERNS = (
    re.compile(r"BEGIN [A-Z0-9 ]*PRIVATE KEY"),
    re.compile(r"\b(?:gho|ghp|ghu|ghs)_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"/Users/(?!\[)[A-Za-z0-9._-]+/"),
    re.compile(r"\b[A-Za-z0-9._-]+@[^\s\"'`<>]+\.local\b", re.IGNORECASE),
)
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
ALLOWED_EMAIL_DOMAINS = frozenset({"example.com", "users.noreply.github.com"})


def is_public_routable_network(net: ipaddress._BaseNetwork) -> bool:
    if (
        net.is_private
        or net.is_loopback
        or net.is_link_local
        or net.is_multicast
        or net.is_reserved
        or net.is_unspecified
    ):
        return False
    if isinstance(net, ipaddress.IPv4Network):
        blocked_v4 = (
            ipaddress.IPv4Network("100.64.0.0/10"),
            ipaddress.IPv4Network("192.0.2.0/24"),
            ipaddress.IPv4Network("198.18.0.0/15"),
            ipaddress.IPv4Network("198.51.100.0/24"),
            ipaddress.IPv4Network("203.0.113.0/24"),
        )
        return not any(net.overlaps(b) for b in blocked_v4)
    blocked_v6 = (ipaddress.IPv6Network("2001:db8::/32"),)
    return not any(net.overlaps(b) for b in blocked_v6)


def parse_and_validate_list(path: Path, errors: list[str]) -> dict:
    name = path.name
    raw = path.read_bytes()
    if b"\r" in raw:
        errors.append(f"{name}: contains CRLF (\\r); must use LF line endings")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"{name}: invalid UTF-8 ({exc})")
        return {"revision": None, "rules": [], "voice_ipv4_count": 0}

    rev_match = REVISION_RE.search(text)
    if not rev_match:
        errors.append(f"{name}: missing valid '# Revision: YYYY-MM-DD-...' header")
    revision = rev_match.group(1) if rev_match else None

    seen_lines: dict[str, int] = {}
    exact_domains: dict[str, int] = {}
    suffix_domains: dict[str, int] = {}
    networks_v4: list[tuple[ipaddress.IPv4Network, int]] = []
    networks_v6: list[tuple[ipaddress.IPv6Network, int]] = []
    rules: list[str] = []

    in_official_voice_block = False
    in_apple_ai_block = False
    voice_ipv4_count = 0
    apple_ai_rules: list[str] = []

    for lineno, line in enumerate(text.splitlines(), 1):
        if line.startswith("# > "):
            stripped_hdr = line.strip()
            in_official_voice_block = stripped_hdr == "# > ChatGPT Voice — official destination IPs"
            in_apple_ai_block = stripped_hdr == "# > Apple Intelligence / Siri ChatGPT"
        if not line or line.startswith("#"):
            if line and line != line.rstrip():
                errors.append(f"{name}:{lineno}: trailing whitespace on comment line")
            continue

        if line != line.strip():
            errors.append(f"{name}:{lineno}: leading or trailing whitespace in '{line}'")
            line = line.strip()

        if FULLWIDTH_RE.search(line):
            errors.append(f"{name}:{lineno}: contains full-width punctuation in '{line}'")

        if line in seen_lines:
            errors.append(f"{name}:{lineno}: duplicate rule '{line}' (first seen at line {seen_lines[line]})")
        else:
            seen_lines[line] = lineno
        rules.append(line)
        if in_apple_ai_block:
            apple_ai_rules.append(line)

        parts = line.split(",")
        rtype = parts[0]
        if rtype not in ALLOWED_TYPES:
            errors.append(f"{name}:{lineno}: unsupported rule type '{rtype}' in '{line}'")
            continue

        for tok in parts[2:]:
            if tok.strip().upper() in FORBIDDEN_POLICY_TOKENS:
                errors.append(f"{name}:{lineno}: remote ruleset must not hardcode policy '{tok}'")

        if rtype in ("DOMAIN", "DOMAIN-SUFFIX"):
            if len(parts) != 2:
                errors.append(f"{name}:{lineno}: {rtype} must have exactly 2 fields, got '{line}'")
                continue
            dom = parts[1]
            if dom != dom.lower() or not DOMAIN_RE.match(dom):
                errors.append(f"{name}:{lineno}: invalid or non-lowercase domain '{dom}'")
                continue
            if dom in FORBIDDEN_EXACT_OR_SUFFIX_DOMAINS or any(
                dom.endswith("." + ex) for ex in FORBIDDEN_EXACT_OR_SUFFIX_DOMAINS
            ):
                errors.append(f"{name}:{lineno}: domain '{dom}' matches permanently excluded list")
            if rtype == "DOMAIN-SUFFIX" and dom in FORBIDDEN_BROAD_SUFFIXES:
                errors.append(f"{name}:{lineno}: overly broad public cloud/CDN root suffix '{dom}' is forbidden")
            if name == "Apple-Direct.list" and (
                dom in APPLE_DIRECT_FORBIDDEN
                or any(dom.endswith("." + ex) for ex in APPLE_DIRECT_FORBIDDEN)
            ):
                errors.append(f"{name}:{lineno}: '{dom}' is forbidden in Apple-Direct.list")

            if rtype == "DOMAIN":
                exact_domains[dom] = lineno
            else:
                suffix_domains[dom] = lineno

        elif rtype == "DOMAIN-WILDCARD":
            if len(parts) != 2 or not parts[1] or "*" not in parts[1] or parts[1] != parts[1].lower():
                errors.append(f"{name}:{lineno}: invalid DOMAIN-WILDCARD '{line}'")

        elif rtype in ("DOMAIN-KEYWORD", "USER-AGENT"):
            if len(parts) != 2 or not parts[1]:
                errors.append(f"{name}:{lineno}: {rtype} must have 2 non-empty fields, got '{line}'")

        elif rtype in ("IP-CIDR", "IP-CIDR6"):
            if len(parts) != 3 or parts[2] != "no-resolve":
                errors.append(f"{name}:{lineno}: {rtype} must have exact format '{rtype},<cidr>,no-resolve', got '{line}'")
                continue
            cidr_str = parts[1]
            try:
                net = (
                    ipaddress.IPv4Network(cidr_str, strict=True)
                    if rtype == "IP-CIDR"
                    else ipaddress.IPv6Network(cidr_str, strict=True)
                )
            except ValueError as exc:
                errors.append(f"{name}:{lineno}: invalid or non-canonical {rtype} '{cidr_str}' ({exc})")
                continue
            if cidr_str != net.with_prefixlen:
                errors.append(f"{name}:{lineno}: non-canonical CIDR notation '{cidr_str}', expected '{net.with_prefixlen}'")
            if not is_public_routable_network(net):
                errors.append(f"{name}:{lineno}: non-public / reserved network '{cidr_str}' is forbidden")
            if isinstance(net, ipaddress.IPv4Network):
                networks_v4.append((net, lineno))
                if in_official_voice_block:
                    voice_ipv4_count += 1
            else:
                networks_v6.append((net, lineno))

    # Intra-file domain suffix redundancy check
    for dom, dline in exact_domains.items():
        for suf, sline in suffix_domains.items():
            if dom == suf or dom.endswith("." + suf):
                errors.append(
                    f"{name}:{dline}: redundant 'DOMAIN,{dom}' already covered by 'DOMAIN-SUFFIX,{suf}' at line {sline}"
                )
    for suf_a, aline in suffix_domains.items():
        for suf_b, bline in suffix_domains.items():
            if suf_a != suf_b and suf_a.endswith("." + suf_b):
                errors.append(
                    f"{name}:{aline}: redundant 'DOMAIN-SUFFIX,{suf_a}' already covered by 'DOMAIN-SUFFIX,{suf_b}' at line {bline}"
                )

    # Intra-file CIDR supernet/subnet redundancy check
    for idx, (net_a, aline) in enumerate(networks_v4):
        for jdx, (net_b, bline) in enumerate(networks_v4):
            if idx != jdx and net_a.subnet_of(net_b):
                errors.append(f"{name}:{aline}: redundant IPv4 '{net_a}' covered by '{net_b}' at line {bline}")
    for idx, (net_a, aline) in enumerate(networks_v6):
        for jdx, (net_b, bline) in enumerate(networks_v6):
            if idx != jdx and net_a.subnet_of(net_b):
                errors.append(f"{name}:{aline}: redundant IPv6 '{net_a}' covered by '{net_b}' at line {bline}")

    return {
        "revision": revision,
        "rules": rules,
        "voice_ipv4_count": voice_ipv4_count,
        "apple_ai_rules": apple_ai_rules,
    }


def check_cross_file_constraints(parsed: dict[str, dict], errors: list[str]) -> None:
    # 1. Mutually exclusive trio: AI-Suite, Anthropic-Shared, Meta-Suite
    for i in range(len(MUTUALLY_EXCLUSIVE_LISTS)):
        for j in range(i + 1, len(MUTUALLY_EXCLUSIVE_LISTS)):
            a, b = MUTUALLY_EXCLUSIVE_LISTS[i], MUTUALLY_EXCLUSIVE_LISTS[j]
            overlap = sorted(set(parsed[a]["rules"]) & set(parsed[b]["rules"]))
            if overlap:
                errors.append(f"Cross-file duplicate rules between {a} and {b}: {overlap[:5]}")

    # 2. Apple-Proxy vs Apple-Direct must not contain identical rule lines
    overlap_apple = sorted(
        set(parsed["Apple-Proxy.list"]["rules"]) & set(parsed["Apple-Direct.list"]["rules"])
    )
    if overlap_apple:
        errors.append(f"Identical rule lines shared between Apple-Proxy.list and Apple-Direct.list: {overlap_apple}")

    # 3. Apple Intelligence rules in AI-Suite.list must also exist in Apple-Proxy.list
    ap_proxy_set = set(parsed["Apple-Proxy.list"]["rules"])
    missing_apple_ai = [r for r in parsed["AI-Suite.list"].get("apple_ai_rules", []) if r not in ap_proxy_set]
    if missing_apple_ai:
        errors.append(
            f"Apple Intelligence rules in AI-Suite.list missing from Apple-Proxy.list (must dual-sync): {missing_apple_ai}"
        )


def check_readme_consistency(parsed: dict[str, dict], errors: list[str]) -> None:
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.exists():
        errors.append("README.md is missing")
        return
    readme = readme_path.read_text(encoding="utf-8")

    # Verify revisions appear in README.md for versioned sections
    for fname in (
        "AI-Suite.list",
        "Anthropic-Shared.list",
        "Meta-Suite.list",
        "Apple-Proxy.list",
        "Apple-Direct.list",
        "Vodafone-DE-WiFiCalling.list",
        "UK-WiFiCalling.list",
    ):
        rev = parsed[fname]["revision"]
        if rev and rev not in readme:
            errors.append(f"README.md out of sync: missing revision '{rev}' for {fname}")

    # Verify exact rule counts in README.md
    ai_cnt = len(parsed["AI-Suite.list"]["rules"])
    anth_cnt = len(parsed["Anthropic-Shared.list"]["rules"])
    meta_cnt = len(parsed["Meta-Suite.list"]["rules"])
    ap_proxy_cnt = len(parsed["Apple-Proxy.list"]["rules"])
    ap_direct_cnt = len(parsed["Apple-Direct.list"]["rules"])
    yt_cnt = len(parsed["YouTube-Media.list"]["rules"])
    ig_cnt = len(parsed["Instagram-Media.list"]["rules"])
    vf_cnt = len(parsed["Vodafone-DE-WiFiCalling.list"]["rules"])
    uk_cnt = len(parsed["UK-WiFiCalling.list"]["rules"])
    voice_cnt = parsed["AI-Suite.list"]["voice_ipv4_count"]

    expected_patterns = [
        ("AI-Suite.list header count", rf"有效规则\s*\*\*{ai_cnt}\s*条\*\*"),
        ("AI-Suite.list sync count", rf"(?:当前文本含|主表)\s*{ai_cnt}\s*条"),
        ("AI-Suite.list voice IPv4 count", rf"包含\s*{voice_cnt}\s*个\s*IPv4\s*/32"),
        ("Anthropic-Shared.list count", rf"Anthropic-Shared\.list\*\*，版本\s*\*\*[^*]+\*\*，共\s*\*\*{anth_cnt}\s*条"),
        ("Meta-Suite.list count", rf"网段合计\s*\*\*{meta_cnt}\s*条\*\*"),
        ("Apple-Proxy.list count", rf"Apple-Proxy\.list\)\*\*（版本\s*\*\*[^*]+\*\*，共\s*\*\*{ap_proxy_cnt}\s*条\*\*"),
        ("Apple-Direct.list count", rf"Apple-Direct\.list\)\*\*（版本\s*\*\*[^*]+\*\*，共\s*\*\*{ap_direct_cnt}\s*条\*\*"),
        ("YouTube-Media.list count", rf"YouTube-Media\.list\)\s*{yt_cnt}\s*条"),
        ("Instagram-Media.list count", rf"Instagram-Media\.list\)\s*{ig_cnt}\s*条"),
        ("Vodafone-DE-WiFiCalling.list count", rf"Vodafone-DE-WiFiCalling\.list\)\*\*（版本\s*\*\*[^*]+\*\*，共\s*\*\*{vf_cnt}\s*条\*\*"),
        ("UK-WiFiCalling.list count", rf"UK-WiFiCalling\.list\)\*\*（版本\s*\*\*[^*]+\*\*，共\s*\*\*{uk_cnt}\s*条\*\*"),
    ]
    for label, pat in expected_patterns:
        if not re.search(pat, readme):
            errors.append(f"README.md out of sync for {label} (expected pattern /{pat}/)")


def count_head_rules(rel_path: str) -> tuple[int | None, int | None]:
    p = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", f"HEAD:{rel_path}"],
        capture_output=True,
        text=True,
    )
    if p.returncode != 0:
        return None, None
    total = 0
    voice = 0
    in_voice = False
    for line in p.stdout.splitlines():
        if line.startswith("# > "):
            in_voice = line.strip() == "# > ChatGPT Voice — official destination IPs"
        if line.strip() and not line.strip().startswith("#"):
            total += 1
            if in_voice and line.startswith("IP-CIDR,"):
                voice += 1
    return total, voice


def check_circuit_breaker(
    list_files: list[str],
    parsed: dict[str, dict],
    allow_large_delete: bool,
    max_drop_ratio: float,
    errors: list[str],
) -> dict[str, tuple[int | None, int]]:
    diffs: dict[str, tuple[int | None, int]] = {}
    for fname in list_files:
        old_total, old_voice = count_head_rules(fname)
        new_total = len(parsed[fname]["rules"])
        diffs[fname] = (old_total, new_total)
        if allow_large_delete or old_total is None or old_total == 0:
            continue
        drop_ratio = (old_total - new_total) / old_total
        if drop_ratio > max_drop_ratio:
            errors.append(
                f"CIRCUIT BREAKER: {fname} dropped from {old_total} to {new_total} rules "
                f"(-{drop_ratio:.1%} > {max_drop_ratio:.0%}). Upstream outage suspected; aborting!"
            )
        if fname == "AI-Suite.list" and old_voice and old_voice > 0:
            new_voice = parsed[fname]["voice_ipv4_count"]
            v_drop = (old_voice - new_voice) / old_voice
            if v_drop > max_drop_ratio:
                errors.append(
                    f"CIRCUIT BREAKER: ChatGPT Voice IPv4 block dropped from {old_voice} to {new_voice} "
                    f"(-{v_drop:.1%} > {max_drop_ratio:.0%}). Upstream chatgpt-voice.json anomaly suspected!"
                )
    return diffs


def check_privacy_and_git_identity(errors: list[str]) -> None:
    skip_parts = {".git", "__pycache__"}
    for path in REPO_ROOT.rglob("*"):
        if any(part in skip_parts for part in path.parts) or not path.is_file():
            continue
        rel = str(path.relative_to(REPO_ROOT))
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for rx in SECRET_PATTERNS:
            m = rx.search(content)
            if m:
                errors.append(f"PRIVACY GATE ({rel}): forbidden secret/local pattern '{m.group(0)}'")
        for m in EMAIL_RE.finditer(content):
            domain = m.group(1).lower()
            if domain.endswith((".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif")):
                continue
            if domain not in ALLOWED_EMAIL_DOMAINS:
                errors.append(f"PRIVACY GATE ({rel}): non-anonymous email '{m.group(0)}'")

    uname = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "config", "user.name"],
        capture_output=True,
        text=True,
    ).stdout.strip()
    uemail = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "config", "user.email"],
        capture_output=True,
        text=True,
    ).stdout.strip()
    if uname != "Tai1win10c" or uemail != "Tai1win10c@users.noreply.github.com":
        errors.append(
            f"GIT IDENTITY GATE: expected 'Tai1win10c <Tai1win10c@users.noreply.github.com>', "
            f"got '{uname} <{uemail}>'"
        )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--allow-large-delete",
        action="store_true",
        help="Bypass the >20%% rule-drop circuit breaker for human-approved restructures.",
    )
    ap.add_argument(
        "--max-drop-ratio",
        type=float,
        default=0.20,
        help="Maximum allowed fraction of rules deleted in a single update (default: 0.20).",
    )
    ap.add_argument(
        "--skip-readme-sync",
        action="store_true",
        help="Validate .list files and print exact counts before updating README.md.",
    )
    args = ap.parse_args()

    errors: list[str] = []
    parsed: dict[str, dict] = {}

    discovered = sorted(p.name for p in REPO_ROOT.glob("*.list"))
    list_files = list(REQUIRED_LIST_FILES) + [f for f in discovered if f not in REQUIRED_LIST_FILES]

    for fname in list_files:
        fpath = REPO_ROOT / fname
        if not fpath.exists():
            errors.append(f"Missing required ruleset file: {fname}")
            parsed[fname] = {"revision": None, "rules": [], "voice_ipv4_count": 0, "apple_ai_rules": []}
            continue
        parsed[fname] = parse_and_validate_list(fpath, errors)

    check_cross_file_constraints(parsed, errors)
    if not args.skip_readme_sync:
        check_readme_consistency(parsed, errors)
    diffs = check_circuit_breaker(list_files, parsed, args.allow_large_delete, args.max_drop_ratio, errors)
    check_privacy_and_git_identity(errors)

    print("=== loon-ai-rules Rule Summary ===")
    for fname in list_files:
        info = parsed[fname]
        old_cnt, new_cnt = diffs.get(fname, (None, len(info["rules"])))
        delta_str = "" if old_cnt is None else f" (delta vs HEAD: {new_cnt - old_cnt:+d})"
        extra = f", voice_ipv4={info['voice_ipv4_count']}" if fname == "AI-Suite.list" else ""
        print(f"  {fname:<30} rev={str(info['revision']):<32} rules={new_cnt:<5}{extra}{delta_str}")

    if errors:
        print(f"\nVALIDATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  [FAIL] {err}", file=sys.stderr)
        return 1

    print("\nALL CHECKS PASSED (syntax, CIDR canonicalization, dedup, README sync, circuit-breaker, privacy & Git identity).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
