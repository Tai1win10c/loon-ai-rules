# AGENTS.md — Automated Maintenance Specification for `Tai1win10c/loon-ai-rules`

This repository hosts personal remote rulesets (`.list`) and Loon V2 plugins (`.lpx`) for fixed-egress AI, Meta, Apple dual-layer split, media offload, XiaoHongShu direct, and roaming WiFi Calling routing. Every automated or interactive agent editing this repository **must** follow these invariants.

---

## 1. Hard Boundaries & Privacy Rules

1. **Repository Scope**: Only read/write `Tai1win10c/loon-ai-rules` (`main` branch). Never modify, create, or push to any other repository under the user's account.
2. **Git Identity**: Commits must always use:
   - `user.name = Tai1win10c`
   - `user.email = Tai1win10c@users.noreply.github.com`
3. **Zero PII / Secrets**: Never commit proxy credentials, tokens, private keys, personal fixed-egress IPs, local macOS paths (`/Users/...`), `.local` hostnames, personal emails, or raw packet logs.
4. **Permanent Exclusions**:
   - **Retained**: `Manus` and `Cue` are intentionally maintained inside `AI-Suite.list`.
   - **Excluded**: Do not re-add `TRAE` (`trae.ai`, `traeapi.us`, `trae-api-*.mchost.guru`), `Dify` (`dify.ai`, `udify.app`), or other China-origin AI services (DeepSeek, Qwen, Doubao, Kimi, Zhipu, MiniMax, etc.).
   - **Excluded routing pollution**: Never add `DOMAIN,www.bing.com`, `DOMAIN-SUFFIX,bing.com`, `accounts.youtube.com`, or `DOMAIN-SUFFIX,youtube.com` into `AI-Suite.list`.
   - **Excluded overbroad cloud/CDN root suffixes**: Never add `DOMAIN-SUFFIX` for multi-tenant roots (`googleapis.com`, `googleusercontent.com`, `gstatic.com`, `cloudflare.com`, `amazonaws.com`, `azureedge.net`, `blob.core.windows.net`, `webpubsub.azure.com`, `sentry.io`, `datadoghq.com`, `workers.dev`, `run.app`, `fastly-edge.com`, `akamaized.net`, `akadns.net`, `edgekey.net`, `edgesuite.net`, `cloudfront.net`, `github.com`, `githubusercontent.com`). Use exact `DOMAIN` for single-host tenant endpoints on shared clouds, **except** for dedicated vendor multi-level zones (such as `*.apple.com.akadns.net`, `*-apple.com.akadns.net`, `apple.com.edgekey.net`, `meta-agents-apps.workers.dev`) where `DOMAIN-SUFFIX` is required to preserve global DNS PoP coverage.
   - **Apple-Direct exclusions**: Never add `apple.news`, `applenewsformat.com`, `comscoreresearch.com`, `AppleDaily`, or squatter domains into `Apple-Direct.list`.

---

## 2. File Roles & Cross-File Invariants

| File | Responsibility | Key Cross-File Invariant |
| --- | --- | --- |
| `AI-Suite.list` | Core overseas AI & agent services, shared OAuth/risk-control, Anthropic inbound CIDRs, ChatGPT Voice IPv4 snapshot | Mutually exclusive with `Anthropic-Shared.list` & `Meta-Suite.list`; **all domain sections must remain above IP-CIDR blocks**; no duplicate `# >` headers |
| `Anthropic-Shared.list` | Optional Claude shared dependencies (Artifacts JS CDNs, hCaptcha, US5 Datadog, CLI plugins/updaters) | 0 overlap with `AI-Suite.list` and `Meta-Suite.list` |
| `Meta-Suite.list` | Meta AI / Muse / AI glasses / Facebook / Instagram / Threads / WhatsApp / Quest / Mapillary / Spark AR / AS32934, AS63293 & AS54115 dual-stack IPv4 & IPv6 | 0 overlap with `AI-Suite.list` and `Anthropic-Shared.list` |
| `Apple-Proxy.list` | Apple Intelligence / Siri AI / PCC + Apple TV+ / Sports (F1/MLS) + Apple News+ + Fitness+ | `# > Apple Intelligence...` section **must maintain exact 1:1 bidirectional parity** with `AI-Suite.list`; narrower `*.apple.com` / `*.icloud.com` rules intentionally precede `Apple-Direct.list` |
| `Apple-Direct.list` | All other native Apple services, Akamai/Akadns/Edgekey CNAMEs, notarization, AS714/AS6185 dual-stack CIDRs | 0 identical rule lines with `Apple-Proxy.list` |
| `YouTube-Media.list` | Optional `googlevideo.com` media proxy offload | Placed before general Google/YouTube rules; never add full `youtube.com` |
| `Instagram-Media.list` | Optional `scontent*.cdninstagram.com` media offload (`DOMAIN-WILDCARD`) | Placed before `Meta-Suite.list`; never add full `instagram.com` or `fbcdn.net` |
| `Vodafone-DE-WiFiCalling.list` | Vodafone Germany (MCC 262 / AS3209 / TS.43 / eSIM ES9+) VoWiFi rules | Placed before `UK-WiFiCalling.list`; paired with `Vodafone-DE-WiFiCalling.lpx` |
| `Vodafone-DE-WiFiCalling.lpx` | Loon V2 plugin (`real-ip`, `include-tun`, `doh.ffmuc.net`, `[MITM]` exclusions) | Must declare `#!name`, `#!desc`, `#!author = Tai1win10c` |
| `UK-WiFiCalling.list` | UK O2 / giffgaff (MCC 234) VoWiFi netblocks & `3gppnetwork.org` fallback | Placed after country-specific MCC VoWiFi rulesets |
| `XiaoHongShu.list` | XiaoHongShu / RedNote `DIRECT` suffixes | Independent `DIRECT` subscription |

### Formatting & Sorting Conventions
- UTF-8, LF line endings, no trailing whitespace, no inline policy targets (`DIRECT`/`PROXY`).
- All `IP-CIDR` / `IP-CIDR6` entries must have canonical zeroed host bits (`strict=True`), public routable prefixes only, and exact `,no-resolve` suffix. Always collapse contiguous ASN/static CIDRs via `ipaddress.collapse_addresses()` (except 1:1 `/32` upstream JSON snapshots such as `chatgpt-voice.json`).
- Within every `# > ...` section, sort deterministically: `DOMAIN-SUFFIX` (A–Z) -> `DOMAIN` (A–Z) -> `DOMAIN-WILDCARD` (A–Z) -> `USER-AGENT` (A–Z) -> `IP-CIDR` (numeric) -> `IP-CIDR6` (numeric).
- Never dump ad-hoc append blocks at the bottom of `AI-Suite.list` after the IP-CIDR sections; merge every new rule into its proper vendor section above the IP blocks.
- Ordering of documentation logs: **`CHANGELOG.md`** prepends new entries at the **top** (reverse-chronological); **`SOURCES.md`** appends new dated sections at the **bottom** (strict chronological order).

---

## 3. Four-Layer Daily Intelligence Workflow

Use the canonical registry at the top of `SOURCES.md`:
1. **Layer 1 (Dynamic IP / JSON / Multi-ASN Dual-Stack BGP & RIR WHOIS)**:
   - Fetch `https://openai.com/chatgpt-voice.json` and diff IPv4 `/32` sets against `AI-Suite.list`.
   - Check `https://platform.claude.com/docs/en/api/ip-addresses` and RIPE RIS `AS399358` (inbound API/Console only — never mix outbound crawler ranges).
   - Check RIPE RIS across **all vendor sister ASNs and dual-stack families (`IP-CIDR` + `IP-CIDR6`)**: Meta (`AS32934`, `AS63293` FACEBOOK-OFFNET, `AS54115` FACEBOOK-CORP) and Apple (`AS714`, `AS6185` + Apple `101555`). Cross-check RIR WHOIS parent allocations when adjacent sister-ASN prefixes belong to the same official netblock, and collapse contiguous ranges via `ipaddress.collapse_addresses()`.
2. **Layer 2 (Official Network / Firewall Allowlists)**:
   - Check OpenAI, Anthropic (Claude Code + Desktop), Cursor / Grok Build, GitHub Copilot, Google AI (Gemini / Antigravity / Vertex Live / Stitch / Jules / Opal), Kiro, Devin, Manus / Cue, Meta / Quest, and Apple enterprise network docs.
3. **Layer 3 (Upstream Community Diffs + Recursive Baseline Gap Sweeps)**:
   - Query recent commits/PRs (last 48–72h) via GitHub API for `v2fly/domain-list-community`, `SukkaW/Surge`, `viewer12/OverseasAI.list`, `Tartarus2014/Loon-Script`, `blackmatrix7/ios_rule_script`, `MetaCubeX/meta-rules-dat`, `NSRingo`, and `ip.net.coffee`; fetch full files when changed.
   - Do **not** rely solely on 72h diffs: recursively expand upstream `include:` sub-lists (e.g., `v2fly` `data/meta` -> `facebook`, `instagram`, `messenger`, `meta-ai`, `oculus`, `threads`, `whatsapp`) and periodically run baseline gap sweeps covering native client auxiliary subsystems (shortlinks/redirectors, map/geolocation tiles, camera/AR engines, sandbox/attachment hosts, hardware telemetry, and dedicated vendor Akamai/CDN CNAMEs).
4. **Layer 4 (Community Issues / Reddit + DoH & RIPE ASN/WHOIS Ownership Gate)**:
   - Check recent 7-day developer issues/changelogs for new WebRTC/LiveKit/TURN relays, remote MCP endpoints, OAuth/SSO/risk-control hosts, and IDE update buckets.
   - Verify non-official/upstream candidate domains via trusted overseas DoH (`https://cloudflare-dns.com/dns-query` or `https://dns.google/resolve`) across `A`, `AAAA`, and `CNAME`, **and verify ownership via RIPE Stat (`prefix-overview` / `whois`)** so resolved IPs/CNAMEs actually belong to the target vendor's ASNs or verified dedicated CDN zones — automatically rejecting dead/parked typosquats and unrelated third-party brand collisions (e.g., `vibes.ai` resolving to AWS `AS16509`).
   - Never treat a fetch failure/timeout as "no change", and never delete existing rules because an upstream failed to fetch.

---

## 4. Mandatory Validation & Commit Workflow

1. **Pre-flight**: Confirm clean `git status`, run `git pull --ff-only origin main`, and run `./scripts/validate_rules.py`.
2. **No-Op Exit**: If there are no substantive rule changes, **do not modify files or create empty commits**.
3. **Edit & Count**: After updating `.list`/`.lpx` files and `# Revision: YYYY-MM-DD-<topic>-<n>` headers, run:
   ```bash
   ./scripts/validate_rules.py --skip-readme-sync
   ```
   Use the script's exact printed rule counts and `voice_ipv4` count to update:
   - `README.md` (top `AI-Suite.list` summary if changed, ChatGPT Voice IPv4 count if changed, and the Master Subscription Table row for each changed `.list` file)
   - `CHANGELOG.md` (prepend concise entry)
   - `SOURCES.md` (append in strict chronological order; use 3–5 compact lines for routine Voice IP rotations, full source URL / SHA / confidence 1–10 / shared impact for new domains/CIDRs)
4. **Hard Commit Gate**: Run full validation:
   ```bash
   ./scripts/validate_rules.py
   ```
   **Exit code MUST be `0` (`ALL CHECKS PASSED`).** Never bypass a `CIRCUIT BREAKER` (>20% rule drop) or pass `--allow-large-delete` in unattended runs; abort and report instead.
5. **Push & Verify**: Commit with `chore(rules): <concise English summary> (YYYY-MM-DD)`, run `git push origin main`, and verify remote HEAD via `git ls-remote origin refs/heads/main` (do not rely on `raw.githubusercontent.com` CDN immediately after push).
