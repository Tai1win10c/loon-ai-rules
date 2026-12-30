# 变更记录

## 2026-12-30 — Claude 与 Google AI 入口

- `AI-Suite.list`（`2026-12-30-ai-entry-1`）新增 3 条精确域名规则 `claude.new`、`claudepages.dev`、`google.ai`，共 1182 条。未删除规则，Voice 保持 859 个 IPv4 /32。

## 2026-12-27 — Meta 全家桶域名与 AS32934/AS63293/AS54115 双栈网段补齐

- **`Meta-Suite.list` 更新至 `2026-12-27-meta-env-1`（63 → 80 条，净增 +17 条）**：
  - 补齐经过 Cloudflare DoH 活性核验直指 Meta AS32934 的客户端短链、硬件遥测、地图与 AR 域名：`facebook-hardware.com`、`fb.gg`、`fbmessenger.com`、`fbsbx.net`、`fburl.com`、`fbwat.ch`、`mapillary.com`、`sparkar.com`、`oculusvr.com` 及 Akamai 静态主机 `fbcdn-a.akamaihd.net`（排除指向第三方 AWS 的非 Meta 域名 `vibes.ai`）。
  - 扩展补齐 Meta 三大官方 BGP ASN（`AS32934` 主网、`AS63293` FACEBOOK-OFFNET 边缘缓存、`AS54115` FACEBOOK-CORP）双栈网段：将 `102.132.96.0/20` 合并归并为 RIR 整段 `102.132.96.0/19`，将 `129.134.0.0/17` 合并归并为 RIR 整段 `129.134.0.0/16`，新增 `102.221.188.0/22`、`163.114.128.0/20`、`199.201.64.0/22`，并首次补入 4 条官方 IPv6 `no-resolve` 前缀（`2620:0:1c00::/40`、`2620:10d:c090::/44`、`2a03:2880::/29`、`2c0f:ef78::/32`），防止原生 App 内置 IPv6 裸地址绕过域名规则泄漏真实运营商 IPv6。
- **巡检规范同步升级**：更新 `AGENTS.md` 与 `SOURCES.md`，将多 ASN 双栈核查、上游 `include:` 子表递归基线扫描及 DoH + RIPE ASN/WHOIS 归属过滤固化为每日巡检标准。

## 2026-12-27 — Google AI Studio 与 Kiro 登录

- `AI-Suite.list`（`2026-12-27-studio-1`）新增 AI Studio 短链、两个 Applets API 和 Kiro 联合登录主机，共 1179 条。未删除规则。ChatGPT Voice 仍为 859 个 IPv4 /32。

## 2026-12-24 — 企业认证、Claude 图表与 iCloud

- `AI-Suite.list`（`2026-12-24-endpoints-1`）新增 Devin 企业域和 3 个 Google 企业服务主机，共 1175 条。ChatGPT Voice 仍为 859 个 IPv4 /32。
- `Anthropic-Shared.list`（`2026-12-24-artifacts-1`）新增 Plotly 脚本 CDN，共 14 条。
- `Apple-Direct.list`（`2026-12-24-icloud-1`）新增两个 iCloud 服务后缀，共 65 条。未删除规则或改动网段。

## 2026-12-22 — 仓库结构化整改、跨地域 CDN 修复与维护规范固化

- **`AI-Suite.list` 重构至 `2026-12-22-rectify-1`（1171 条，`voice_ipv4=859`）**：
  - 保留本轮新增的 Claude 云端网关（`claude.googleapis.com`、`aws-external-anthropic.{us-east-1,us-west-2}.api.aws`）、`gemini.admin.google.com` 及 5 个精确 `*.googleapis.com` 端点；恢复按现行口径保留的 5 个 `Manus` 后缀以及保障 ChatGPT 实时语音/人机验证一致性的 `livekit.cloud`、`arkoselabs.com` 后缀。
  - 彻底清理原文件 IP 网段之后散落的 11 个临时追加分组，将全部 46 条域名归并回 IP 块之上的规范厂商分组，并与 `Apple-Proxy.list` 保持 24 == 24 Apple Intelligence 严格双向同步。
- **`Meta-Suite.list` 更新至 `2026-12-22-routes-2`（63 条）**：保留新增 AS32934 IPv4 网段，恢复 Muse 专属租户后缀 `meta-agents-apps.workers.dev` 并完成全表确定性排序。
- **`Apple-Direct.list` 更新至 `2026-12-22-direct-2`（63 条）**：保留 `upload.appleschoolcontent.com` 与新增 AS714 双栈网段，将 5 条连续 `144.178.*` 子网聚合为规范 `144.178.0.0/18`；将仅覆盖美区 DoH 节点的 21 条 Akamai 精确主机校正为 14 条 Apple 专有 Akamai 区域后缀（含新增 `swu-apple.com.akadns.net`、`apple.com.edgesuite.net`、`icloud.com.edgesuite.net`）+ 2 条精确 `akamaized.net` 入口，保障全球多地域 PoP 稳定直连。
- **全量文档与自动化门禁升级**：
  - 统一全部 10 个 `.list` 头部与分组内确定性排序（最终条数：`AI-Suite 1171`、`Meta-Suite 63`、`Apple-Direct 63`、`Apple-Proxy 59`、`Anthropic-Shared 13`、`Vodafone-DE-WiFiCalling 9`、`XiaoHongShu 6`、`UK-WiFiCalling 3`、`Instagram-Media 2`、`YouTube-Media 1`）。
  - 重写 `README.md` 建立覆盖全部 10 个 `.list` + 1 个 `.lpx` 的单一事实「订阅总览与推荐优先级」总表，清理重复段落与过期备注；恢复 `SOURCES.md` 严格时间正序、升级顶部四层核查入口并补齐 `2026-12-21` VoWiFi 溯源。
  - 新增 `AGENTS.md` 固化每日维护规范，升级 `scripts/validate_rules.py`（新增无重复分组、禁止 IP 后追加域名、Apple AI 双向对齐、非语音 CIDR 聚合检查、`.lpx` 校验及全 10 表 `README.md` 同步门禁）。

## 2026-12-22 — 云端入口、Apple 双表和稳定路由

- AI-Suite 1161 → 1166（+17 / −12），Meta-Suite 60 → 62（+4 / −2），Apple-Direct 59 → 75（+27 / −11）。按规则集合统计，改写匹配类型计为一增一减。
- Claude 增加 Google Cloud 和两个 AWS 区域入口，补入 Gemini 企业管理台。Apple AI 分组同步为 24 条。ChatGPT Voice 保持 859 个 IPv4 /32（+0 / −0）。
- 移除 Manus 五个后缀，保留 Cue。收窄 Arkose、Google API 和 Apple CDN 匹配。撤下 LiveKit 整域及 Muse Workers 通配后缀，未确认的租户可能改走后续策略。
- 新增 Apple 学校上传主机和 AS714 双栈覆盖，补齐 Meta AS32934 稳定 IPv4 区间。未采用爬虫、Webhook 或仅见于 BGP 的 Anthropic 地址。
- AI-Suite.list 1166 条、Anthropic-Shared.list 13 条、Meta-Suite.list 62 条、Apple-Proxy.list 59 条、Apple-Direct.list 75 条、XiaoHongShu.list 6 条。

## 2026-12-22 — AI Agent 与可选媒体分流

- 主表新增 Manus 和 Cue 六个后缀、Grok Bot 精确入口和 Azure OpenAI 后缀，将四个 Devin 精确主机合并到 devin.ai 后缀，净增 5 条，共 1161 条。Anthropic 共享表保持 13 条。
- Meta 表将 Muse 专属 Workers 主机改为同租户后缀，共 60 条。
- OpenAI 官方语音清单 859 个地址未变。
- 新增可选 YouTube-Media.list（1 条）和 Instagram-Media.list（2 条），分别绑定媒体代理。Instagram 也会分走图片和头像。原有账号规则保留。

## 2026-12-21 — 补齐实测抓包发现的德国沃达丰 TS.43 鉴权与 eSIM 端点

- `Vodafone-DE-WiFiCalling.list` 升级至 `2026-12-21-vodafone-de-vowifi-2`（共 9 条规范化规则，0 重复、0 冗余）：根据 iPhone 实测抓包补入 `DOMAIN-SUFFIX,entitlement.vodafone.com`（覆盖 iOS `Entitlement/2.0` 实际调用的 `de-prod.entitlement.vodafone.com:4445`）与 `DOMAIN,sm-v4-018-a-gtm.pr.go-esim.com`（德国沃达丰 G+D eSIM ES9+ 端点），防止落入美区兜底。
- `Vodafone-DE-WiFiCalling.lpx` 同步补充 `*.entitlement.vodafone.com` 的 `real-ip` 与德国 DoH `[Host]` 映射，并新增 `[MITM]` 排除规则 `-*.entitlement.vodafone.com, -sm-v4-018-a-gtm.pr.go-esim.com` 避免全局抓包时干扰运营商鉴权证书校验。

## 2026-12-21 — 新增德国沃达丰与英国漫游 WiFi Calling 远程规则集及底层增强插件

- 新增 `Vodafone-DE-WiFiCalling.list`（版本 `2026-12-21-vodafone-de-vowifi-1`，共 7 条规范化规则，0 重复、0 冗余）：覆盖 `doh.ffmuc.net`、`mcc262.3gppnetwork.org`、`mcc262.pub.3gppnetwork.org`、`vodafone-ip.de`、`vodafone.de` 以及 AS3209 网段 `139.7.0.0/16` 与 `145.253.0.0/16`，直接绑定既有 `德国自动策略`。
- 新增 `UK-WiFiCalling.list`（版本 `2026-12-21-uk-vowifi-1`，共 3 条规范化规则）：将本地英国 O2 / giffgaff 规则（`31.94.0.0/16`、`87.194.0.0/16`、`3gppnetwork.org`）迁出至远程订阅并排在 `Vodafone-DE-WiFiCalling.list` 之后，避免本地规则优先级遮蔽远程订阅。
- 新增 `Vodafone-DE-WiFiCalling.lpx` 底层增强插件：通过 `[General]` 注入 `real-ip` 与 `include-tun` 解决 Fake-IP 导致远端代理 DNS 空应答及 TUN 路由接管问题，并通过 `[Host]` 将德国沃达丰域名定向至德国慕尼黑无过滤 DoH（`https://doh.ffmuc.net/dns-query`）。

## 2026-12-17 — 新增 Apple 双层独立订阅（Apple-Proxy + Apple-Direct）

- 新增独立代理订阅 `Apple-Proxy.list`（版本 `2026-12-17-apple-proxy-1`，共 59 条规则，0 重复）：整合 Apple Intelligence / Siri AI / Private Cloud Compute（24 条）、Apple TV+ 与体育直播 / Formula 1 / F1 / Apple Sports（22 条，含 `tv.apple.com`、`umc-tempo-api.apple.com`、`uts-api.itunes.apple.com`、`play-edge/hls*.itunes.apple.com` 及 `f1.com`/`f1tv.com`/`formula1.com`）、Apple News / News+ 与 Apple Fitness+（13 条）。
- 新增独立直连订阅 `Apple-Direct.list` 并整理至 `2026-12-17-apple-direct-3`（共 59 条规范化规则，0 重复、0 冗余）：包含 25 条 Apple 核心/媒体/短链根后缀、14 条 Akamai/Akadns/Edgekey 负载均衡与 CNAME 路由（覆盖 APNs 推送、OCSP、系统更新与商店 CDN）、7 条开发者框架与 macOS 公证端点、以及 13 条官方 AS714/AS6185 IPv4/IPv6 `no-resolve` 网段。
- 两份订阅配合使用：`Apple-Proxy.list` 绑定固定美区代理并置于 `Apple-Direct.list`（`DIRECT`）之前，实现「AI 与锁区内容走代理，其余全部 Apple 原生服务直连」；如同时使用 WeatherKit / Maps / TestFlight 插件可通过 `pin=true` 保持插件特定规则优先级。

## 2026-12-15 — 同步语音快照并补齐服务端点

- OpenAI 语音目的 IPv4 /32 更新至 859 个，新增 22 个，按官方快照移出 12 个。
- 主表增加 21 条域名规则，覆盖 Cursor 后续登录、Devin Desktop、Kiro 登录、AI Studio 和 Antigravity、Gemini Live 区域连接及 Workspace 侧栏、NotebookLM Android 音频和 Stitch。主表共 1156 条。
- Anthropic 可选表加入 Claude 登录浏览器验证使用的 hCaptcha 后缀，共 13 条。
- Meta 独立表加入 2 条 Muse 文件与内嵌应用候选，共 60 条。来源和用途置信度见 SOURCES.md。

## 2026-12-08 — 语音与模型目录更新

- OpenAI 官方语音清单同步至 849 个 IPv4 /32，新增 405 个，无移除。
- GitHub Copilot 补齐 3 条 Foundry Local 语音模型目录规则；OpenAI 新增 1 条社区遥测候选。
- 主表 1125 条，Anthropic 可选表 12 条，Meta 独立表 58 条。具体证据和共享影响见 SOURCES.md。

## 2026-12-01 — 更新官方语音地址并去除共享表重复

- 采用 OpenAI 官方 2026-11-24 UTC 快照，新增 33 个语音目标 IPv4 /32，无移除，语音块 444 条。
- 主表去除两条与 Anthropic 可选表重复的 Datadog US5 遥测规则。主表 716 条，Anthropic 可选表 12 条，Meta 独立表 58 条。

## 2026-12-01 — 补齐认证/支付风控/Google 资格校验及 Meta 核心基础设施

- `AI-Suite.list` 更新至 `2026-12-01-endpoints-1`（共 685 条有效规则，0 重复、0 冗余）：
  - **Google 登录与 AI 资格校验**：补入 `accounts.google.com`、`myaccount.google.com`、`oauth2.googleapis.com`、`oauthaccountmanager.googleapis.com`、`accountcapabilities-pa.googleapis.com`、`people-pa.googleapis.com`、`signaler-pa.clients6.google.com`、`alkaliapps-pa.clients6.google.com` 与 `recaptcha.net`；刻意不纳入 `accounts.youtube.com`，避免与 YouTube 高速分流策略耦合拖慢 4K/8K 视频。
  - **Stripe Radar / 认证 / 验证码 / 地区锁**：将 `js.stripe.com` 升级为 `stripe.com` 与 `stripe.network`；补入 `openai.auth0.com`、`perplexity.auth0.com`，将 WorkOS 与 Arkose 收敛为 `workos.com`、`workoscdn.com`、`authkit.app`、`arkoselabs.com`；补入 Statsig（`featuregates.org`、`featureassets.org`、`statsigapi.net`、`prodregistryv2.org`）、Claude US5 Datadog 遥测主机及 `livekit.cloud` 整域后缀。
  - **Apple Intelligence / PCC & 其他 AI 补齐**：合入 Siri / Private Cloud Compute 关键域名（`guzzoni.apple.com`、`smoot.apple.com`、`mask*.icloud.com`、`mask*.apple-dns.net` 等 11 条）；补齐 Cursor `anysphere.inc`、Windsurf `exafunction.com`、Perplexity `pplx.com`、Google Labs 后缀及 `stitch.withgoogle.com` / `idx.google.com` / `studio.firebase.google.com`；将 Grok 关联的 `x.com` 升级为后缀并补入 `twitter.com` / `twimg.com`（同步移除已被覆盖的冗余 `grok.x.com`）。
- `Meta-Suite.list` 更新至 `2026-12-01-meta-1`（共 58 条有效规则）：
  - 新增 `tfbnw.net`、`fbinfra.net`、`fbcdn.com`、`accountkit.com`、`llamameta.net`、`wit.ai`、`metaquest.com`、`workplace.com` 8 条域名后缀。
  - 新增 19 条 Meta 官方 AS32934 IPv4 网段（`IP-CIDR,...,no-resolve`），覆盖 WhatsApp / Messenger 直连裸 IP 通道且不依赖客户端 ASN 数据库。

## 2026-11-24 — 补充 Gemini Notebook Enterprise 与 Kiro 端点

- Gemini Notebook Enterprise 增加 3 条精确主机规则，覆盖 Google Identity 与 Workforce Identity Federation 迁移地址。
- Kiro 增加专用遥测域名后缀 `kiro.aws.dev`。主表 654 条。官方语音快照 411 条，经回读对比一致。

## 2026-11-24 — 拆分 Meta 独立订阅

- 新增 `Meta-Suite.list`（31 条），覆盖 Meta AI、Muse、Meta Account、Facebook、Instagram、Messenger、Threads、WhatsApp 及 Quest / Oculus。包含可追溯的精确第三方中继、验证与诊断主机。
- 从 `AI-Suite.list` 移除已迁移的 10 条 Meta 规则，主表为 650 条。原主表订阅用户需另启用 Meta 订阅。

## 2026-11-23 — 新增小红书 / RedNote 直连订阅

- 新增独立的 `XiaoHongShu.list`。继承社区清单并补上 `rednote.com` 与 `rednotecdn.com`。
- 使用域名后缀匹配，绑定 `DIRECT` 后覆盖已观察到的小红书主页、API 和静态资源请求。规则文本已核对，Loon 实机命中待验证。

## 2026-11-19 — 对照 Net.Coffee 补充 Claude 和 OpenAI

- 新增 11 条 OpenAI 精确主机规则，覆盖社区列出的 CDN、资产、Arkose、遥测、Crixet 及部分历史 Azure 实时推送主机。
- 新增 3 条 Claude 精确社区候选和 3 条 Anthropic 官方入站 CIDR。可选的 Anthropic 共享表为 12 条。
- ChatGPT 语音更新至官方 2026-11-16 快照，新增 9 个 IPv4 目的地址，语音规则共 411 条。
- 主表 660 条。证据、共享影响和待验证用途见 SOURCES.md。

## 2026-11-19 — 补充 Antigravity、Cursor 和 GitHub Copilot 主机

- 新增 14 条精确域名规则，覆盖 Antigravity 的日志、API 和更新主机，Cursor 的 Agent 文件同步和远程组件，以及 GitHub Copilot 的实时 WebSocket。
- `play.googleapis.com` 为 Google 共享主机，其他应用访问该主机时也会走订阅绑定的策略。来源与用途见 SOURCES.md。
- `AI-Suite.list` 更新至 `2026-11-19-endpoints-1`，共 634 条。独立可选的 `Anthropic-Shared.list` 共 12 条。

## 2026-11-11 — 补充 Grok 与 Meta 登录入口

- 新增精确规则 `DOMAIN,x.com`、`DOMAIN,instagram.com`、`DOMAIN,www.instagram.com`。这些主机上的普通网页请求也会命中同一策略。
- `AI-Suite.list` 更新至 `2026-11-11-login-1`，共 620 条。独立可选的 `Anthropic-Shared.list` 共 12 条。

## 2026-11-10 — 缩小 Bing 分流范围

- 从主表移除 `DOMAIN,www.bing.com`，避免普通 Bing 搜索命中该条。保留其他 Copilot 条目。
- `AI-Suite.list` 更新至 `2026-11-10-bing-1`，共 617 条。独立可选的 `Anthropic-Shared.list` 共 12 条。
- 重新获取 OpenAI 官方语音 JSON，402 条地址与仓库快照一致。

## 2026-11-03 — ChatGPT Voice 官方地址同步

- AI-Suite.list 更新至 2026-11-03-voice-1，共 618 条。官方语音 IPv4 /32 从 23 条增至 402 条，新增 379 条，移除 0 条。
- 2026-11-03 成功读取 [OpenAI 官方 JSON](https://openai.com/chatgpt-voice.json)，上游时间为 2026-10-27 UTC。仅同步公开目的地址，UDP 转发需另行验证。
- Anthropic-Shared.list 仍为独立可选订阅，共 12 条。

## 2026-11-02 — Anthropic 共享依赖补充

- 新增独立可选 Anthropic-Shared.list，版本 2026-11-02-anthropic-shared-1，12 条精确 DOMAIN 规则。
- 补充官方列出的 Artifacts JS CDN、可选遥测、插件/安装/发行说明/更新主机。来源与用途见 SOURCES.md。
- AI-Suite.list 内容与版本不变，仍为 239 条；两个文件无重复规则。需要补充同出口覆盖时另加订阅并绑定相同策略。
- 说明共享主机会影响其他应用，官方可访问要求不等于全部必须同出口；并未承诺任意插件/MCP/云端请求全链路固定。
- 每周任务同步维护新文件，但本次不扩充其他 AI 的共享依赖。
- 未写入固定出口地址、节点、账号、密码或订阅凭据；只操作 loon-ai-rules。
- 发布后回读校验新文件、去重与主文件不变，并验证原始下载地址。

## 2026-11-02 — non-cn-1

- 版本：2026-11-02-non-cn-1。以已发布的 241 条为基线，移除 6 条、补充 4 条，现为 239 条。
- 移除 TRAE：trae.ai、traeapi.us、trae-api-sg.mchost.guru、trae-api-us.mchost.guru。
- 按项目来源口径移除 Dify：dify.ai、udify.app。Dify 有美国运营主体；此移除不表示其注册地为中国，来源歧义见 SOURCES.md。
- 新增 claude.app（Claude 官方桌面网络文档）、augment.dev、copilotprodattachments.blob.core.windows.net、copilot-stg.com（最新社区清单）。后面三项是补齐当前遗漏，不宣称为最近新上线接口。
- 核查 viewer12 社区聚合最新文件、其最近提交、Claude/Cursor/Copilot 官方网络文档，并搜索 Reddit 线索；未给所有服务逐项实测。
- Google 的 business.gemini.google、Windsurf 的 windsurf-telemetry.codeium.com、api.githubcopilot.com 等已有后缀覆盖，未重复添加。
- 官方 chatgpt-voice.json 仍因内容类型未能读取，保留旧快照并标明待复核。
- 每周维护任务加入排除中国来源 AI 的范围限制；共享服务不会仅因同时被中国服务使用就整体移除。
- 仅修改 loon-ai-rules，原始订阅地址不变。

## 2026-10-27 — community-1

- 版本标记：2026-10-27-community-1。有效规则由 193 增至 241，新增 48 条；原有规则未删除。
- Muse 补入 metaaivm.com、metaaiusercontent.com、meta.com、facebook.com、fbcdn.net、cdninstagram.com；auth.meta.com 由 meta.com 后缀覆盖。
- 同步扩充 ChatGPT Voice、Claude、Google AI/NotebookLM/Antigravity、GitHub Copilot、Perplexity、JetBrains、Microsoft Copilot、Grok、Windsurf 的社区候选域名。
- 用户已明确授权覆盖优先，允许基于 GitHub、Reddit 和开发者用户分享收录候选，不限官方文档；用途未完全确认的条目标注社区候选。
- 共享域名会影响 Facebook、Instagram、Google、Bing、GitHub 等非 AI 请求。本轮按用户授权纳入；来源与置信度见 SOURCES.md。
- 每周任务已修改：检查全部已收录 AI，主动检索 GitHub 源码/规则/提交/Issues/PR、Reddit、开发者分享。
- 原始订阅地址保持不变。客户端更新后可搜索版本标记和 metaaivm.com 验证同步。
- 发布后回读检查规则数量、重复、语法形态和正文一致性；未替用户设备验证实际拉取。

## 2026-10-27 — 首次发布

- 将用户提供的 AI Suite 基线整理为 AI-Suite.list；按服务分组，不在文件内写死代理策略。
- 根据 OpenAI 官方网络允许列表补入精确规则 frontend-apps-multi-region.workos.com。来源见 SOURCES.md。
- 保留原先已有的共享依赖并注明对非 AI 服务的影响；没有扩大到整个 cloudflare.com、googleapis.com 或 githubusercontent.com。
- lh5.googleusercontent.com 在原始规则中已经存在；上一轮对话将其误列为遗漏，首次发布没有重复添加。
- 新的 Google/GitHub 共享依赖候选暂不加入；等待用途与影响范围核验。
- ChatGPT Voice IP 保留用户现有快照；官方 JSON 本次未成功读取，未宣称更新完成。
- IPPure/icanhazip 检测规则继续由用户本地管理，未混入 AI 服务列表。
- 完成文本语法形态、重复条目检查及发布后回读一致性检查；尚未在用户设备实测 Loon 导入与全服务请求覆盖。
- 创建独立的 ChatGPT 每周检查任务：每周二上午，Asia/Singapore；不是 GitHub Actions。可确证的精确新增直接更新，扩大共享范围的变更先确认。

维护仅限 Tai1win10c/loon-ai-rules；禁止修改账号下其他仓库。
