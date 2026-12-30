# Loon AI Rules

面向个人固定出口与精细化分流的 Loon 远程规则集与底层插件仓库。首次发布：2026-10-27。

当前版本：**2026-12-30-ai-entry-1**。有效规则 **1182 条**（补齐 Claude 新对话、Claude Pages 和 Google AI 搜索入口，Apple Intelligence 双表各 24 条，保留 Manus 与 Cue，继续排除 TRAE、Dify 及其他中国来源 AI）；详见 [CHANGELOG.md](CHANGELOG.md)。

> 所有远程 `.list` 规则文件均**不包含**代理节点、账号、密码或个人固定出口 IP；分流策略统一在 Loon 订阅端绑定。请始终使用下表中的 `raw.githubusercontent.com` 原始链接，不要使用 GitHub 网页 `blob` 地址。

---

## 订阅总览与推荐优先级

在 Loon 的远程规则中按以下**从上到下**的顺序排列，可避免宽泛规则抢先遮蔽精细规则：

| 优先级 | 文件（点击获取 Raw 订阅地址） | 当前版本 | 规则数 | 推荐绑定策略 | 用途与顺序要求 |
| --- | --- | --- | --- | --- | --- |
| 1 | [YouTube-Media.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/YouTube-Media.list) | `2026-12-22-media-1` | **1 条** | 同地区低成本媒体代理 | 可选；剥离 `googlevideo.com` 大流量音视频，排在通用 Google/YouTube 规则前 |
| 2 | [Instagram-Media.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Instagram-Media.list) | `2026-12-22-media-1` | **2 条** | 同地区低成本媒体代理 | 可选；剥离 `scontent*.cdninstagram.com` 媒体下载（需支持 `DOMAIN-WILDCARD`），排在 `Meta-Suite.list` 前 |
| 3 | [AI-Suite.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/AI-Suite.list) | `2026-12-30-ai-entry-1` | **1182 条** | 固定出口代理（如 `IPRoyal-Chain`） | 核心海外 AI 主表（含 Manus、Cue、Claude 云端网关、认证链、支付风控、Anthropic 入站 CIDR 与 ChatGPT Voice 官方 IPv4） |
| 4 | [Anthropic-Shared.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Anthropic-Shared.list) | `2026-12-24-artifacts-1` | **14 条** | 与 `AI-Suite.list` 相同 | 可选；Claude 登录 hCaptcha、Artifacts JS 库、US5 Datadog 遥测与 CLI 更新共享主机 |
| 5 | [Meta-Suite.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Meta-Suite.list) | `2026-12-27-meta-env-1` | **80 条** | 固定出口代理（如 `IPRoyal-Chain`） | 独立订阅；Meta AI、Muse、AI 眼镜、FB/IG/Threads/WhatsApp/Quest、Mapillary/Spark AR 及 AS32934/AS63293/AS54115 官方双栈网段 |
| 6 | [Apple-Proxy.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Apple-Proxy.list) | `2026-12-17-apple-proxy-1` | **59 条** | 固定美区代理 | Apple Intelligence / Siri AI / PCC、Apple TV+ 与体育（F1/MLS）、Apple News+、Fitness+；**必须排在 `Apple-Direct.list` 之前** |
| 7 | [Apple-Direct.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Apple-Direct.list) | `2026-12-24-icloud-1` | **65 条** | `DIRECT` | 其余全部 Apple 原生服务（APNs、iMessage、iCloud、App Store、全球 Akamai 专有区、公证与 AS714/AS6185 聚合双栈网段）；紧排在 `Apple-Proxy.list` 之后 |
| 8 | [Vodafone-DE-WiFiCalling.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.list) | `2026-12-21-vodafone-de-vowifi-2` | **9 条** | `德国自动策略` | 德国沃达丰（MCC 262 / AS3209 / TS.43 / eSIM ES9+）漫游 VoWiFi；**必须排在 `UK-WiFiCalling.list` 之前** |
| 9 | [UK-WiFiCalling.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/UK-WiFiCalling.list) | `2026-12-21-uk-vowifi-1` | **3 条** | `英国自动策略` | 英国 O2 / giffgaff（MCC 234）漫游 VoWiFi 网段与 `3gppnetwork.org` 兜底后缀 |
| 10 | [XiaoHongShu.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/XiaoHongShu.list) | `2026-11-23-xiaohongshu-1` | **6 条** | `DIRECT` | 小红书 / RedNote 站点、API 与静态 CDN 独立直连 |
| 插件 | [Vodafone-DE-WiFiCalling.lpx](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.lpx) | Loon V2 插件 | — | 配合 #8 启用 | 注入 `real-ip`、`include-tun`、德国无过滤 DoH（`doh.ffmuc.net`）及 TS.43/eSIM `[MITM]` 排除 |

### 仓库文档与工具

| 文件 | 用途 |
| --- | --- |
| [SOURCES.md](SOURCES.md) | 四层常态化核查入口（L1–L3）、历史证据溯源与维护判据 |
| [CHANGELOG.md](CHANGELOG.md) | 每次规则变更摘要与核验记录 |
| [AGENTS.md](AGENTS.md) | 面向定时/自动化维护 Agent 的仓库工程规范与红线约束 |
| [scripts/validate_rules.py](scripts/validate_rules.py) | Loon 语法、CIDR 规范化、去重、Apple AI 双表对齐、`.lpx` 校验、README 同步、异常熔断与隐私门禁脚本 |

Loon 官方订阅规则文档：https://nsloon.app/docs/Rule/sub_rule/

---

## 分模块使用说明

### 1. AI 核心与可选共享补充（`AI-Suite.list` + `Anthropic-Shared.list`）

- 将 `AI-Suite.list` 绑定到你的固定出口策略（如 `IPRoyal-Chain`），排在宽泛 Google、Apple、Microsoft 及兜底代理规则之前。
- **范围口径**：主表包含海外主流 AI / Agent 服务并正常维护 **Manus** 与 **Cue**；排除其他中国来源 AI（已移除 TRAE 及按项目起源口径移除的 Dify；共享云/字体基础设施不因此整域删除）。
- **验证本地同步**：在 Loon 手动刷新订阅后，确认已下载规则包含以下标记与条目：

```text
# Revision: 2026-12-30-ai-entry-1
DOMAIN-SUFFIX,cue.im
DOMAIN-SUFFIX,manus.ai
DOMAIN,grok.bot
DOMAIN,apple-carry-relay.cloudflare.com
DOMAIN,us-central1-aiplatform.googleapis.com
```

- **可选补充 `Anthropic-Shared.list`**（不替代主表，需与主表绑定同一策略）：覆盖 Claude 官方文档列出的登录 hCaptcha、Artifacts JS 库、可选 US5 Datadog 遥测及 CLI 插件/更新共享主机（`github.com`、`raw.githubusercontent.com`、`registry.npmjs.org`、`storage.googleapis.com`、`cdnjs.cloudflare.com`、`formulae.brew.sh`）。域名分流无法区分发起应用，非 Claude 访问这些主机也会命中同策略，可随时单独停用。来源：[Claude Code 网络要求](https://code.claude.com/docs/en/network-config)、[Claude Desktop 网络要求](https://code.claude.com/docs/en/desktop)。

### 2. 可选大流量媒体分流（`YouTube-Media.list` + `Instagram-Media.list`）

两份订阅可独立启停，推荐绑定与固定出口**同地区**的稳定低成本媒体代理，用于卸载音视频大流量而不影响账号/OAuth 固定出口：

- `YouTube-Media.list`：仅匹配 `googlevideo.com`，排在通用 Google/YouTube 规则前；`accounts.google.com` 与 `oauth2.googleapis.com` 仍由 `AI-Suite.list` 走固定出口。
- `Instagram-Media.list`：通过 `DOMAIN` + `DOMAIN-WILDCARD` 匹配 `scontent*.cdninstagram.com`，排在 `Meta-Suite.list` 之前（会同时分走视频、图片与头像）；若本地已有 `cdninstagram.com` 规则抢先匹配，请将两条媒体规则置前。不要将整个 `youtube.com`、`instagram.com` 或 `fbcdn.net` 指向媒体策略。

### 3. Meta 独立订阅（`Meta-Suite.list`）

涵盖 Meta AI、Muse、AI 眼镜云端、Facebook、Messenger、Instagram、Threads、WhatsApp、Quest / Oculus / Horizon、Mapillary 街景地图、Spark AR 与 AS32934 / AS63293 / AS54115 官方双栈 IPv4/IPv6 `no-resolve` 网段，与 `AI-Suite.list` 零重复。未开启 `Instagram-Media.list` 时，普通社交与媒体下载也会走该策略；AI 眼镜经本地临时 Wi-Fi 的传输仍由手机直连处理。

### 4. Apple 双层分流（`Apple-Proxy.list` -> `Apple-Direct.list`）

- `Apple-Proxy.list`（绑定美区固定代理）**必须排在** `Apple-Direct.list`（绑定 `DIRECT`）之前，实现「Apple Intelligence / Siri AI / PCC、Apple TV+、F1/体育直播、Apple News+、Fitness+ 走代理，其余全部 Apple 原生服务直连」。
- `AI-Suite.list` 与 `Apple-Proxy.list` 对 24 条 Apple Intelligence / Siri PCC 规则保持 1:1 双向同步，确保仅订阅 `AI-Suite.list` 或同时启用 Apple 双层订阅的设备均无遗漏。
- 如同时启用 WeatherKit / Maps（iRingo）或 TestFlight 插件，请在 Loon 中为对应插件开启 `pin=true`。

### 5. 运营商漫游 WiFi Calling（`Vodafone-DE-WiFiCalling` + `UK-WiFiCalling` + `.lpx`）

- `Vodafone-DE-WiFiCalling.list`（绑定 `德国自动策略`）必须排在 `UK-WiFiCalling.list`（绑定 `英国自动策略`，含 `3gppnetwork.org` 兜底后缀）之前。
- 同步启用 [Vodafone-DE-WiFiCalling.lpx](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.lpx) 插件：注入 `real-ip`（防止 Fake-IP 导致远端 DNS 查询沃达丰权威记录返回空应答）、`include-tun`（接管 AS3209 网段 `139.7.0.0/16`、`145.253.0.0/16`）、定向德国慕尼黑无过滤 DoH（`https://doh.ffmuc.net/dns-query`），并在 `[MITM]` 排除 `*.entitlement.vodafone.com` 与 `sm-v4-018-a-gtm.pr.go-esim.com`。

### 6. 小红书 / RedNote 直连（`XiaoHongShu.list`）

独立订阅并绑定 `DIRECT`，覆盖 `xiaohongshu.com`、`rednote.com` 及对应 CDN / 风控后缀；更新后可在 Loon 日志核查 `webapi.rednote.com:443` 命中 `DIRECT`。

---

## 当前边界

- 现有共享主机（Google OAuth/字体、Stripe、WorkOS、Statsig、Arkose、X 登录等）会同时影响访问相同域名的非 AI 流量；官方防火墙允许列表仅代表可访问性要求，规则集不承诺未来任意新增域名、第三方 MCP 或云端服务端出站零泄漏。
- ChatGPT Voice 使用 2026-12-30 复核的 OpenAI 官方 JSON 快照（上游日期 2026-12-11 UTC），包含 859 个 IPv4 /32 目的地址。语音 UDP 转发、IPv6 与代理链稳定性需在设备端另行验证。

---

## 自动化维护与校验门禁

本仓库采用**每日自动化巡检 + 本地脚本强门禁**维护模式，详细规范见 [AGENTS.md](AGENTS.md)：

- 每日按 [SOURCES.md](SOURCES.md) 的四层入口（官方动态 IP/ASN 接口 -> 官方防火墙文档 -> 上游社区仓库增量 Diff -> 开发者社区线索 + 海外 DoH 活性核验）检查新增端点。
- 无实质规则变化时不产生空提交；抓取失败保留现有规则并如实报告。
- 每次提交前必须通过全量自动校验（语法、CIDR 归零与私网拦截、单表/跨表去重、Apple AI 双向同步、`.lpx` 插件校验、README 计数对齐、>20% 删减自动熔断及隐私/Git 身份门禁）：

```bash
./scripts/validate_rules.py
```
