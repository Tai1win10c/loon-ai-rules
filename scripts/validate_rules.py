#!/usr/bin/env python3
"""Automated validation, deduplication, parity, plugin, circuit-breaker, README-sync, and privacy gate for loon-ai-rules."""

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

NON_IP_TYPES = frozenset({
    "DOMAIN",
    "DOMAIN-SUFFIX",
    "DOMAIN-WILDCARD",
    "DOMAIN-KEYWORD",
    "USER-AGENT",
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
    # Excluded China-origin AI services (Manus and Cue are intentionally retained)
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
LPX_SECTION_RE = re.compile(r"^\[[A-Za-z0-9_-]+\]$")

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
        return {"revision": None, "rules": [], "voice_ipv4_count": 0, "apple_ai_rules": []}

    rev_match = REVISION_RE.search(text)
    if not rev_match:
        errors.append(f"{name}: missing valid '# Revision: YYYY-MM-DD-...' header")
    revision = rev_match.group(1) if rev_match else None

    seen_lines: dict[str, int] = {}
    seen_sections: dict[str, int] = {}
    exact_domains: dict[str, int] = {}
    suffix_domains: dict[str, int] = {}
    networks_v4: list[tuple[ipaddress.IPv4Network, int]] = []
    networks_v6: list[tuple[ipaddress.IPv6Network, int]] = []
    non_voice_v4: list[ipaddress.IPv4Network] = []
    non_voice_v6: list[ipaddress.IPv6Network] = []
    rules: list[str] = []

    in_official_voice_block = False
    in_apple_ai_block = False
    seen_ip_rule = False
    voice_ipv4_count = 0
    apple_ai_rules: list[str] = []

    for lineno, line in enumerate(text.splitlines(), 1):
        if line.startswith("# > "):
            stripped_hdr = line.strip()
            if stripped_hdr in seen_sections:
                errors.append(
                    f"{name}:{lineno}: duplicate section header '{stripped_hdr}' "
                    f"(first seen at line {seen_sections[stripped_hdr]})"
                )
            else:
                seen_sections[stripped_hdr] = lineno
            in_official_voice_block = stripped_hdr == "# > ChatGPT Voice — official destination IPs"
            in_apple_ai_block = stripped_hdr.startswith("# > Apple Intelligence")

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

        if name == "AI-Suite.list":
            if rtype in ("IP-CIDR", "IP-CIDR6"):
                seen_ip_rule = True
            elif seen_ip_rule and rtype in NON_IP_TYPES:
                errors.append(
                    f"{name}:{lineno}: non-IP rule '{line}' appears after IP-CIDR blocks "
                    f"(place all domain sections above IP blocks)"
                )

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
                errors.append(
                    f"{name}:{lineno}: {rtype} must have exact format '{rtype},<cidr>,no-resolve', got '{line}'"
                )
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
                errors.append(
                    f"{name}:{lineno}: non-canonical CIDR notation '{cidr_str}', expected '{net.with_prefixlen}'"
                )
            if not is_public_routable_network(net):
                errors.append(f"{name}:{lineno}: non-public / reserved network '{cidr_str}' is forbidden")
            if isinstance(net, ipaddress.IPv4Network):
                networks_v4.append((net, lineno))
                if in_official_voice_block:
                    voice_ipv4_count += 1
                else:
                    non_voice_v4.append(net)
            else:
                networks_v6.append((net, lineno))
                non_voice_v6.append(net)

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

    # Enforce CIDR aggregation on non-Voice ASN/static IP blocks
    if len(non_voice_v4) > 1:
        collapsed_v4 = list(ipaddress.collapse_addresses(non_voice_v4))
        if len(collapsed_v4) < len(non_voice_v4):
            errors.append(
                f"{name}: adjacent IPv4 CIDRs can be collapsed from {len(non_voice_v4)} to {len(collapsed_v4)} "
                f"via ipaddress.collapse_addresses()"
            )
    if len(non_voice_v6) > 1:
        collapsed_v6 = list(ipaddress.collapse_addresses(non_voice_v6))
        if len(collapsed_v6) < len(non_voice_v6):
            errors.append(
                f"{name}: adjacent IPv6 CIDRs can be collapsed from {len(non_voice_v6)} to {len(collapsed_v6)} "
                f"via ipaddress.collapse_addresses()"
            )

    return {
        "revision": revision,
        "rules": rules,
        "voice_ipv4_count": voice_ipv4_count,
        "apple_ai_rules": apple_ai_rules,
    }


def validate_lpx_plugins(errors: list[str]) -> list[str]:
    plugins = sorted(REPO_ROOT.glob("*.lpx"))
    names = []
    for path in plugins:
        name = path.name
        names.append(name)
        raw = path.read_bytes()
        if b"\r" in raw:
            errors.append(f"{name}: contains CRLF (\\r); must use LF line endings")
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{name}: invalid UTF-8 ({exc})")
            continue

        has_name = False
        has_desc = False
        has_author = False
        sections_seen = 0
        for lineno, line in enumerate(text.splitlines(), 1):
            if line and line != line.rstrip():
                errors.append(f"{name}:{lineno}: trailing whitespace")
            if not line:
                continue
            if line.startswith("#!name"):
                has_name = True
            elif line.startswith("#!desc"):
                has_desc = True
            elif line.startswith("#!author"):
                if "Tai1win10c" not in line:
                    errors.append(f"{name}:{lineno}: #!author must be Tai1win10c, got '{line}'")
                has_author = True
            elif line.startswith("["):
                if not LPX_SECTION_RE.match(line):
                    errors.append(f"{name}:{lineno}: malformed plugin section header '{line}'")
                sections_seen += 1

        if not has_name:
            errors.append(f"{name}: missing #!name metadata")
        if not has_desc:
            errors.append(f"{name}: missing #!desc metadata")
        if not has_author:
            errors.append(f"{name}: missing #!author metadata")
        if sections_seen == 0:
            errors.append(f"{name}: missing [General]/[Host]/[MITM] plugin sections")
    return names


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

    # 3. Bidirectional 1:1 parity on Apple Intelligence / Siri PCC rules between AI-Suite.list and Apple-Proxy.list
    ai_apple = set(parsed["AI-Suite.list"].get("apple_ai_rules", []))
    ap_apple = set(parsed["Apple-Proxy.list"].get("apple_ai_rules", []))
    if not ai_apple or not ap_apple:
        errors.append("Missing '# > Apple Intelligence...' section in AI-Suite.list or Apple-Proxy.list")
    else:
        only_in_ai = sorted(ai_apple - ap_apple)
        only_in_ap = sorted(ap_apple - ai_apple)
        if only_in_ai:
            errors.append(
                f"Apple Intelligence rules in AI-Suite.list missing from Apple-Proxy.list (must dual-sync): {only_in_ai}"
            )
        if only_in_ap:
            errors.append(
                f"Apple Intelligence rules in Apple-Proxy.list missing from AI-Suite.list (must dual-sync): {only_in_ap}"
            )


def check_readme_consistency(list_files: list[str], parsed: dict[str, dict], errors: list[str]) -> None:
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.exists():
        errors.append("README.md is missing")
        return
    readme = readme_path.read_text(encoding="utf-8")

    # 1. Verify top summary for AI-Suite.list and ChatGPT Voice IPv4 count
    ai_rev = parsed["AI-Suite.list"]["revision"]
    ai_cnt = len(parsed["AI-Suite.list"]["rules"])
    voice_cnt = parsed["AI-Suite.list"]["voice_ipv4_count"]

    if ai_rev and not re.search(rf"当前版本：\*\*{re.escape(ai_rev)}\*\*。有效规则\s*\*\*{ai_cnt}\s*条\*\*", readme):
        errors.append(
            f"README.md top summary out of sync (expected '当前版本：**{ai_rev}**。有效规则 **{ai_cnt} 条**')"
        )
    if not re.search(rf"包含\s*{voice_cnt}\s*个\s*IPv4\s*/32", readme):
        errors.append(f"README.md out of sync for ChatGPT Voice IPv4 count (expected '包含 {voice_cnt} 个 IPv4 /32')")

    # 2. Verify Master Subscription Table row for ALL .list files
    for fname in list_files:
        rev = parsed[fname]["revision"]
        cnt = len(parsed[fname]["rules"])
        if not rev:
            continue
        row_pat = rf"\[{re.escape(fname)}\]\([^)]+\)\s*\|\s*`{re.escape(rev)}`\s*\|\s*\*\*{cnt}\s*条\*\*"
        if not re.search(row_pat, readme):
            errors.append(
                f"README.md Master Table out of sync for {fname} "
                f"(expected row with `[{fname}](...) | `{rev}` | **{cnt} 条**`)"
            )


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
        help="Validate .list/.lpx files and print exact counts before updating README.md.",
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

    lpx_plugins = validate_lpx_plugins(errors)
    check_cross_file_constraints(parsed, errors)
    if not args.skip_readme_sync:
        check_readme_consistency(list_files, parsed, errors)
    diffs = check_circuit_breaker(list_files, parsed, args.allow_large_delete, args.max_drop_ratio, errors)
    check_privacy_and_git_identity(errors)

    print("=== loon-ai-rules Rule Summary ===")
    for fname in list_files:
        info = parsed[fname]
        old_cnt, new_cnt = diffs.get(fname, (None, len(info["rules"])))
        delta_str = "" if old_cnt is None else f" (delta vs HEAD: {new_cnt - old_cnt:+d})"
        extra = f", voice_ipv4={info['voice_ipv4_count']}" if fname == "AI-Suite.list" else ""
        print(f"  {fname:<30} rev={str(info['revision']):<32} rules={new_cnt:<5}{extra}{delta_str}")
    if lpx_plugins:
        print(f"  Plugins validated: {', '.join(lpx_plugins)}")

    if errors:
        print(f"\nVALIDATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  [FAIL] {err}", file=sys.stderr)
        return 1

    print(
        "\nALL CHECKS PASSED (syntax, CIDR canonicalization, dedup, section order, Apple AI parity, "
        "LPX plugins, README sync, circuit-breaker, privacy & Git identity)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
