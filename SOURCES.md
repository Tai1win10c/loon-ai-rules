# 来源与核验状态

## 首次发布：2026-10-27

AI-Suite.list 以用户提供的现用规则为基线。首次发布没有逐个平台重新核实全部接口；来源链接不等于本次已逐条验证。原文中的地区限制和“已验证”日期未直接沿用为当前结论。

### 本次已读取并核实

- OpenAI 网络允许列表：https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps
  - 确认 frontend-apps-multi-region.workos.com，补入精确 DOMAIN 规则。
  - 其余 OpenAI 允许列表多数已被原后缀或精确规则覆盖。
  - 文档确认语音地址持续变化；[官方 JSON](https://openai.com/chatgpt-voice.json) 于 2026-11-03 成功读取。上游时间戳为 2026-10-27T22:28:21.782457+00:00，含 402 个 IPv4 /32 语音目的地址，较旧快照增加 379 个且无移除。
- Loon 订阅规则：https://nsloon.app/docs/Rule/sub_rule/
  - 远程规则文件各行使用 Loon 规则语法，策略在订阅端绑定。

### 四层常态化核查入口（L1–L3 维护索引）

下列入口为每日自动化维护的权威核查清单（配合 [AGENTS.md](AGENTS.md) 执行；抓取失败保留现网规则并如实记录）：

| 层级 | 服务 / 源 | 核查入口 |
| --- | --- | --- |
| L1 动态 IP | OpenAI ChatGPT Voice | https://openai.com/chatgpt-voice.json |
| L1 官方/BGP | Anthropic 入站 CIDR & AS399358 | https://platform.claude.com/docs/en/api/ip-addresses ；https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS399358 |
| L1 BGP ASN & WHOIS | Meta AS32934 / AS63293 / AS54115 (双栈) | https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS32934 ；https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS63293 ；https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS54115 |
| L1 BGP ASN | Apple AS714 / AS6185 | https://support.apple.com/en-us/101555 ；https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS714 |
| L2 官方文档 | OpenAI / ChatGPT / Codex | https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps |
| L2 官方文档 | Claude Code / Desktop | https://code.claude.com/docs/en/network-config ；https://code.claude.com/docs/en/desktop |
| L2 官方文档 | Cursor / Grok Build | https://cursor.com/docs/enterprise/network-configuration ；https://cursor.com/help/troubleshooting/sign-in-domains ；https://docs.grok.com/x-subscription/sign-in-domains |
| L2 官方文档 | GitHub Copilot | https://docs.github.com/en/copilot/reference/copilot-allowlist-reference |
| L2 官方文档 | Google Gemini / Vertex Live | https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/gemini-app-firewall-settings ；https://docs.cloud.google.com/gemini/platform/models/live-api/start-manage-session |
| L2 官方文档 | Google Antigravity / Labs / Stitch / Opal | https://antigravity.google/docs/enterprise ；https://antigravity.google/docs/business/networking/ ；https://developer.chrome.com/docs/devtools/ai-assistance/get-started ；https://labs.google/fx/faq ；https://developers.google.com/opal/faq |
| L2 官方文档 | Kiro / Devin / Manus & Cue | https://kiro.dev/docs/privacy-and-security/firewalls/ ；https://docs.devin.ai/desktop/devin-desktop-faq ；https://open.manus.im/docs/v2/website ；https://help.cue.im/en/articles/18457236-how-are-cue-and-manus-accounts-and-subscriptions-related |
| L2 官方文档 | Meta / Quest / AI Glasses | https://help.managexr.com/en/articles/6994017-network-requirements ；https://engineering.fb.com/2026/09/23/security/private-processing-meta-ai-glasses/ |
| L3 社区上游 | v2fly / SukkaW / OverseasAI / Loon-Script / blackmatrix7 / MetaCubeX / NSRingo / Net.Coffee | https://github.com/v2fly/domain-list-community/tree/master/data ；https://github.com/SukkaW/Surge ；https://github.com/viewer12/OverseasAI.list ；https://github.com/Tartarus2014/Loon-Script ；https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Loon ；https://github.com/MetaCubeX/meta-rules-dat ；https://ip.net.coffee/claude/site.html ；https://ip.net.coffee/gpt/site.html |

> 已移除项目说明：TRAE、Dify 及其他中国来源 AI（主表保留 Manus 与 Cue）均在排除范围内，不再列入常规核查入口。

## 维护判据

1. 新增必须记录来源、日期、用途和精确/共享属性。
2. 用户于 2026-10-27 授权覆盖优先：可追溯社区规则、开发者源码、GitHub Issues/PR 和 Reddit 用户实测可作为候选收录依据，不要求等待官方确认；须明确证据等级。
3. 官方防火墙允许列表解决“可访问性”；不证明每个主机必须同一个出口。
4. 抓取失败、重定向或暂时无请求，不构成删除依据。
5. 用户已同意 Muse 共享 Meta/Facebook/Instagram 依赖及其他 AI 的合理社区依赖补充；今后同类有据新增可直接提交。可能破坏功能的删除、无明确边界的全球 CDN 整域扩大仍需确认。
6. 不公开账号、代理密码、固定出口地址或原始请求日志。

## 2026-10-27 — community-1 扩充证据

此次直接读取 GitHub 文件内容，按用户“宁可信其有、覆盖优先”的偏好收录候选；收录不等于已证实每个域名都是客户端必需。社区聚合可能互相引用，不能当作独立多源证明。

| 来源 | 文件与读取时 blob SHA | 本轮用途 |
| --- | --- | --- |
| Tartarus2014/Loon-Script | [Muse.lsr](https://github.com/Tartarus2014/Loon-Script/blob/master/Rule/Other/Muse.lsr)，00467353b638053c1e47ab58b1bd2b80c4321a20 | Muse 的 meta.com、facebook.com、fbcdn.net、cdninstagram.com、metaaivm.com 共享覆盖 |
| Tartarus2014/Loon-Script | [AI.lsr](https://github.com/Tartarus2014/Loon-Script/blob/master/Rule/Other/AI.lsr)，d898ba73791eb759c053ef3b1484ef94182d6273 | LiveKit、Perplexity cloudinary、JetBrains grazie.ai、Copilot Bing 主机 |
| v2fly/domain-list-community | [data/meta](https://github.com/v2fly/domain-list-community/blob/master/data/meta)，dcbab601e4d9da424fc61f5a19159f70698ab80e | metaaiusercontent.com、metaaivm.com |
| viewer12/OverseasAI.list | [OverseasAI.list](https://github.com/viewer12/OverseasAI.list/blob/main/rule/Surge/OverseasAI/OverseasAI.list)，04cce5ab5c54fc3979dec8bcb92348b0d5eda956 | 本轮 Claude、Google、Copilot、Grok、Windsurf、LiveKit、Perplexity 候选的主要聚合来源 |
| Meta 官方 SDK | [service.py](https://github.com/facebookincubator/muse-gadget-sdk/blob/main/linux/src/musegadget/service.py)，4afd2a25931148b9e69dc7007ea28f5070015439 | 默认连接主机 hatch.metaaivm.com；证明 Muse Gadget 使用，不代表所有 Muse 客户端均使用 |
| Meta 官方公告 | https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/ | 明确链接 muse.ai、security.muse.ai、introducing.muse.ai，产品关联已确认 |

说明：auth.meta.com 已被此次 meta.com 后缀覆盖；未重复添加。GitHub 的 github.githubassets.com、avatars.githubusercontent.com、collector.github.com、api.mcp.github.com 沿用此前官方网络清单比对候选，本轮接受共享覆盖。www.googleapis.com、www.gstatic.com 同样属于共享主机。

### 置信度与影响

- 9/10：muse.ai 官方产品关系与 SDK 中 hatch.metaaivm.com 的存在。
- 8/10：表内社区规则确实收录相关域名，文件已直接读取。
- **6/10（待验证）**：社区候选对当前客户端的具体用途、每项是否必需，以及全功能覆盖程度。本轮按用户授权先收录，未进行全服务运行时实测。
- meta.com、facebook.com、fbcdn.net、cdninstagram.com、Bing、Google 静态资源、Firebase 认证与 GitHub 公共资源会影响非 AI 流量；不是 Muse 独享。
- 未加入缺乏本轮可靠关联证据的 museai.com、ecto1.ai，也未加入整个 livekit.cloud、cloudflare.com 或 googleapis.com。

### Reddit 与其他开发者分享

每周检查全部已收录 AI 服务，必须主动检索 GitHub 规则/源码/提交/Issues/PR、Reddit 及开发者用户分享。Reddit 原帖能作为用户实测证据，但不将未经核实的故障归因写成事实。

本轮搜索到 [Gemini macOS 登录排查](https://www.reddit.com/r/GeminiAI/comments/1xemr7z/anyone_else_locked_out_of_the_gemini_mac_app/) 中提及 robinfrontend-pa.googleapis.com（本轮仅搜索返回的帖文摘录，未读全部评论；该域名原已覆盖），未据此添加新域名。其他 Reddit 检索本轮未带来足够明确的新域名。

## 2026-11-02 — non-cn-1 范围与更新核查

排除中国来源 AI；不按创始人姓名或族裔判断。不收录 TRAE、Dify，也不自动引入 DeepSeek、Qwen、豆包、Kimi、智谱、MiniMax 等。共享 Google、Microsoft、CDN 域名不因被中国服务使用而整体移除。

### 本次移除

- TRAE 项目来源：[ByteDance 官方 trae-agent](https://github.com/bytedance/trae-agent)。移除 trae.ai、traeapi.us 及两个 trae-api-*.mchost.guru 精确主机，不删除整个 mchost.guru。
- Dify 来源存在口径差异：[LangGenius 官方 GitHub 简介](https://github.com/langgenius) 表明项目由前腾讯云 DevOps 团队成员创建；[当前官方服务条款](https://www.dify.ai/legal/terms-of-service) 表示从美国加州运营。本次按用户“来自中国”的项目来源口径移除 dify.ai、udify.app，不据此将其称为中国注册公司。将 Dify 纳入排除范围是本次执行假设，置信度 **6/10（口径待用户校准）**。

### 本次补充

| 规则 | 证据 | 状态 |
| --- | --- | --- |
| DOMAIN-SUFFIX,claude.app | [Claude Desktop 官方网络要求](https://code.claude.com/docs/en/desktop#network-access-requirements) 明列 claude.app 和其子域，包含 livepreview | 9/10；补齐现有遗漏 |
| DOMAIN-SUFFIX,augment.dev | 最新 viewer12/OverseasAI.list | 社区候选，实际依赖用途 6/10 |
| DOMAIN,copilotprodattachments.blob.core.windows.net | 最新 viewer12/OverseasAI.list | 社区候选，实际依赖用途 6/10 |
| DOMAIN-SUFFIX,copilot-stg.com | 最新 viewer12/OverseasAI.list | 社区候选，可能涉及测试环境；实际依赖用途 6/10 |

社区文件：[OverseasAI.list](https://github.com/viewer12/OverseasAI.list/blob/main/rule/Surge/OverseasAI/OverseasAI.list)，读取时 blob SHA 82ce74e39f1c62cdd786f63a20faa4dd21b33e5e；最近提交 [0bf767ab](https://github.com/viewer12/OverseasAI.list/commit/0bf767abf300fe236bbd486dfcc1d9a9f3de431d)。这不证明上述域名都是最近才上线，也不能把聚合仓库视为独立多源核实。

### 检查范围与限制

对照现有所有服务分组与上述社区清单，并读取 [Cursor 网络文档](https://cursor.com/docs/enterprise/network-configuration)、[Copilot 允许列表](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)、Claude Desktop 官方要求；未逐平台抓取运行时请求。api.githubcopilot.com 已被 githubcopilot.com 覆盖；business.gemini.google 已被 gemini.google 覆盖；windsurf-telemetry.codeium.com 已被 codeium.com 覆盖，故不重复添加。

本轮搜索 GitHub 与 Reddit 新线索，Reddit 未返回足够具体的新域名证据；[LiveKit 防火墙文档](https://docs.livekit.io/deploy/admin/firewall/) 确认媒体主机形态，但不单独证明 ChatGPT 必需，不增加整个 livekit.cloud。OpenAI https://openai.com/chatgpt-voice.json 再次因抓取工具不支持返回内容类型失败，保留现有地址而不宣称已核验最新。

## 2026-11-02 — Anthropic-Shared.list

版本：2026-11-02-anthropic-shared-1，独立可选的 12 条精确 DOMAIN 规则，与主文件一起使用，不复制核心后缀。

来源：[Claude Code 网络配置](https://code.claude.com/docs/en/network-config) 的 Network access requirements / Third-party hosts for artifact fonts and libraries，以及 [Desktop 网络要求](https://code.claude.com/docs/en/desktop#network-access-requirements)。正文已读取，未仅依赖搜索摘要。

| 主机 | 官方列出的使用情境 |
| --- | --- |
| cdnjs.cloudflare.com、cdn.jsdelivr.net、cdn.tailwindcss.com、code.jquery.com、unpkg.com | Artifacts 加载 JS 库；由具体 Artifact 内容决定是否请求 |
| http-intake.logs.us5.datadoghq.com | 可选操作遥测 |
| browser-intake-us5-datadoghq.com | 可选错误报告，受功能启用条件限制 |
| storage.googleapis.com | 插件安装计数/元数据及旧版原生安装更新 |
| registry.npmjs.org | npm 插件、依赖、npx MCP、npm/bun 安装 |
| github.com | 插件/marketplace 克隆 |
| raw.githubusercontent.com | 发行说明/启动时变更记录 |
| formulae.brew.sh | Homebrew 安装的更新版本检查 |

官方文档要求的是按功能可访问，并未要求所有共享主机同出口。对于组织 IP 允许列表，官方明确提到 bridge.claudeusercontent.com 应与 claude.ai、api.anthropic.com 同出口；这些已由主文件覆盖。本次补充的同出口必要性是用户偏好，不能作为官方要求陈述。

未重复添加已在主文件的 fonts.googleapis.com、fonts.gstatic.com。未将整个 githubusercontent.com、googleapis.com、cloudflare.com 加入。googlesource 的动态检出主机、自选插件 URL、外部 MCP/账号认证及云端服务出站不作全量覆盖保证。

证据置信度 9/10（官方文档主机与用途）；**6/10（待实测）**：该用户的具体使用中是否请求每个共享主机、是否需固定出口，以及全链路完整性。精确主机被其他程序使用时同样会走其绑定策略；共享文件停用不影响核心后缀规则。

## 2026-11-10 — Bing 搜索主机与语音快照复核

- 主表移除 `DOMAIN,www.bing.com`。该主机同时承载普通 [Bing 搜索](https://www.bing.com/)，其他 Copilot 条目保留。主表 617 条，独立可选 Anthropic 共享表 12 条。
- 重新读取 [OpenAI 官方语音 JSON](https://openai.com/chatgpt-voice.json)，上游时间戳为 2026-10-27T22:28:21.782457+00:00，402 个 IPv4 /32 与仓库快照一致。

## 2026-11-11 — Grok 与 Meta 登录入口

- `x.com` 是 X 授权入口。[Grok FAQ](https://docs.x.ai/grok/faq) 说明连接 X 账号会进入 X 单点登录，[X 帮助](https://help.x.com/en/managing-your-account/connect-or-revoke-access-to-third-party-apps) 说明网页授权可能要求在 `x.com` 登录。
- `instagram.com` 和 `www.instagram.com` 按精确主机匹配，用于覆盖 Instagram 登录入口。[Meta 开发者 FAQ](https://developers.meta.com/vr/faqs/) 说明同一账户中心可以启用跨账号登录。具体客户端是否使用这些入口需通过请求日志确认。
- 这三个主机也承载普通网页流量。主表 620 条，独立可选的 Anthropic 共享表 12 条。

## 2026-11-19 — Antigravity、Cursor 和 GitHub Copilot 网络主机

- Antigravity 新增 `play.googleapis.com`、`aicode.googleapis.com` 和两个专用 Cloud Run 更新主机。[Google Cloud 官方部署说明](https://docs.cloud.google.com/docs/security/compliance/deploy-antigravity-us-public-sector#disable_optional_apis) 将它们列为桌面端和 CLI 会调用的可选 API。文档更新于 2026-11-10，2026-11-19 核对。[2026-02-25 的公开桌面日志](https://github.com/lbjlaq/Antigravity-Manager/issues/2115) 将 `play.googleapis.com/log` 标为 Clearcut 上传。该主机由多个 Google 应用共享，精确域名规则也会匹配其他应用访问该主机的流量。官方关联与日志用途置信度 9/10。
- Cursor 新增两个 `agent-stores.s3` 主机和 `cursor.blob.core.windows.net`。[Cursor 官方网络说明](https://cursor.com/docs/enterprise/network-configuration) 分别列为技能与 Agent 文件同步、Windows Remote SSH 组件下载。组件下载可能由远端机器发起。用途置信度 9/10，2026-11-19 核对。
- GitHub Copilot 新增官方列出的七个 `production-copilot-host*.webpubsub.azure.com` 精确主机，用于 Copilot on GitHub 的实时事件和更新。[GitHub 官方允许列表](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)，用途置信度 9/10，2026-11-19 核对。
- 主表 634 条。独立可选的 Anthropic 共享表 12 条。以上主机是否需固定出口，以及用户设备的实际命中，仍需按使用场景验证（6/10）。

## 2026-11-19 — 对照 Net.Coffee 的 Claude 与 ChatGPT 规则

- 逐项读取 Net.Coffee 的域名表、各客户端导出和引用的社区清单，按主机、后缀和网段匹配去重。Claude 的登录、MCP、用户内容和 Maps 有现行规则，Datadog 的 `browser-intake-us5-datadoghq.com` 已在可选表。ChatGPT 和 Codex 官方 WebSocket 主机及三个 Net.Coffee 所列 LiveKit 主机已覆盖。[Claude](https://ip.net.coffee/claude/site.html) · [ChatGPT](https://ip.net.coffee/gpt/site.html) · [Claude Code 官方网络文档](https://code.claude.com/docs/en/network-config) · [OpenAI 官方网络文档](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)
- Anthropic API 和 Console 的官方入站目标为 `153.61.224.0/22`、`160.79.104.0/23` 和 `2607:6bc0::/48`（9/10）。采用 `no-resolve` 匹配 IP 目的地址。Net.Coffee 的 IPv4 /21 属官方出站用途，IPv6 /32 为更宽的地址范围。AS399358 的公示路由与产品入站范围有差异，采用可核验的官方入站网段。[Anthropic IP 文档](https://platform.claude.com/docs/en/api/ip-addresses) · [RIPE RIS](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS399358) · [Loon IP 规则](https://nsloon.com.cn/ip-rule)
- OpenAI 资产补入 `openai.com.cdn.cloudflare.net`、`openaiassets.blob.core.windows.net` 和 `openaicom.imgix.net`，为社区清单所列的租户级主机（用途 7/10）。加入 `crixet.com`，OpenAI 已确认收购 Crixet 并演进为 Prism；旧域名在当前登录或编辑流程中的角色待核实（6/10）。[v2fly OpenAI](https://github.com/v2fly/domain-list-community/blob/master/data/openai) · [OpenAI Prism 公告](https://openai.com/index/introducing-prism/)
- `client-api.arkoselabs.com` 和 `openai-api.arkoselabs.com` 见 Net.Coffee 和 blackmatrix7 的 2025-06-06 快照；社区指向人机验证，当前触发条件待验证（6/10）。`browser-intake-datadoghq.com` 为社区列出的共享遥测入口（用途 7/10）。区域 Sentry 主机 `o33249.ingest.us.sentry.io` 在 2026 年 Codex 问题记录中有反馈上传请求（8/10）。通用 Arkose 和 Datadog 主机也可能承载其他应用流量。[blackmatrix7 Loon](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/OpenAI/OpenAI.list) · [v2fly OpenAI](https://github.com/v2fly/domain-list-community/blob/master/data/openai) · [Codex 反馈记录](https://github.com/openai/codex/issues/40822)
- Azure 实时推送补入三条历史公开主机 `chatgpt-async-webps-prod-eastus-{17,18,23}.webpubsub.azure.com`（大括号仅简写，规则为逐条精确域名）。17 和 23 来自 2024 年的用户请求记录，18 来自公开规则。当前版本是否仍使用这些主机待验证（6/10）。较新 Loon 构建才支持域名通配，其他同类动态主机仍需按日志补充，避免影响整个 Azure Web PubSub。[OpenAI 社区](https://community.openai.com/t/chatgpt-not-streaming-results/612095) · [EFF Issue](https://github.com/EFForg/privacybadger/issues/2949) · [ShadowWhisperer](https://github.com/ShadowWhisperer/BlockLists/blob/master/Lists/AI) · [Loon 规则文档](https://nsloon.app/en/docs/Rule/)
- Claude 补入三个精确社区候选 `anthropic.auth0.com`、`anthropic-com.ghost.io` 与 `anthropic.com.cdn.cloudflare.net`。2026-11-19 对照公开清单，三者分别被列为认证、内容和 CDN 候选，现行客户端用途缺少实测佐证（6/10）。只覆盖所列主机。[Net.Coffee Claude](https://ip.net.coffee/claude/site.html) · [社区检查脚本](https://github.com/th3weird0/Claude-IP-Check/blob/main/ClaudeCheck.v2.8.ps1)
- 暂缓通用 Sentry、Statsig、Persona、Fathom、NTP、关键字以及整 ASN 分流。此类规则可能覆盖其他应用或域名，且缺少足以确定当前 Claude 或 ChatGPT 客户端目标的专用主机证据。Claude 的 Persona 合作有官方确认，不能据此判定整个第三方域必须同出口。上游衍生清单中的额外同名域和共享主机也保留待核实。[Claude 身份核验](https://support.claude.com/en/articles/14328960-identity-verification-on-claude) · [v2fly Anthropic](https://github.com/v2fly/domain-list-community/blob/master/data/anthropic)
- 成功读取 OpenAI 官方语音快照，标记时间 `2026-11-16T01:33:53.175979+00:00`。411 个 IPv4 /32 目的地址，新增 9 个，无移除（9/10）。主表从 634 条增至 660 条，独立可选 Anthropic 共享表为 12 条。语法与差集已核对，设备实际出口仍需在 Loon 请求记录内验证。[OpenAI 语音 JSON](https://openai.com/chatgpt-voice.json)

## 2026-11-23 — XiaoHongShu.list

- 社区基线：[blackmatrix7 的 Loon 小红书清单](https://github.com/blackmatrix7/ios_rule_script/blob/master/rule/Loon/XiaoHongShu/XiaoHongShu.list)（核对时的文件 blob 为 `e352f70386d6523fbba5fe9bb8e8f535fd07d6a4`），保留 `fengkongcloud.com`、`xhscdn.com`、`xhscdn.net` 和 `xiaohongshu.com`。
- `rednote.com`：在小红书网页版流量中观察到 `www.rednote.com` 和 `webapi.rednote.com`。使用后缀规则覆盖主页、API 和其他同域子域名。
- `rednotecdn.com`：在同一次网页流量中观察到多个该域下的静态资源主机。使用后缀规则覆盖同一 CDN 域下的资源。
- 来源是社区规则与 Safari/Loon 请求的域名核对。规则覆盖已通过文本检查，客户端导入及实际分流需要另外验证。

## 2026-11-24 — Meta 独立订阅

- Meta Account 官方公告确认 Facebook、Instagram、Messenger、Threads、Meta AI、眼镜及 Quest 共用账号体系，WhatsApp 接入可选。Threads 从 threads.net 迁往 threads.com，保留两者覆盖迁移入口。[Meta Account](https://about.fb.com/news/2026/04/meta-account/) · [Threads](https://about.fb.com/news/2025/04/new-features-threads-web-experience/)
- 交叉对照 GitHub 的 v2fly Meta 及应用清单、blackmatrix7 Loon 清单、MetaCubeX 规则项目，以及 Netify 与 WhatsApp Web 响应头记录。采用活跃服务域、短链及可追溯 CDN/附件域。社区清单中的拼写变体、历史品牌防御域和全量共享 CDN 不纳入。Quest Graph、CDN 与企业网络说明用于核对设备相关后缀。[v2fly](https://github.com/v2fly/domain-list-community/tree/master/data) · [blackmatrix7](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Loon) · [MetaCubeX](https://github.com/MetaCubeX/meta-rules-dat) · [Netify](https://www.netify.ai/resources/domains/meta.com) · [Quest 网络](https://help.managexr.com/en/articles/6994017-network-requirements) · [WhatsApp Web 响应头](https://whogetsmydata.com/website/web.whatsapp.com)
- 第三方只收精确主机。Fastly 中继见 Instagram 客户端静态分析与 WhatsApp Web 响应头，配置主机见 Muse Web 脚本扫描。Cloudflare 中继见 Facebook 网页策略记录。Meta 官方确认眼镜 Private Processing 使用 Fastly 或 Cloudflare，但未把这些精确主机指派给眼镜固件或语言包。网页上的 WhatsApp Arkose 主机是可见的验证候选，当前触发条件待核验（6/10）。[Instagram 客户端分析](https://github.com/akitaonrails/instagram-analysis/blob/main/docs/04-network-endpoints.md) · [Muse 扫描](https://whogetsmydata.com/website/muse.ai) · [Facebook 扫描](https://whogetsmydata.com/website/facebook.com) · [Meta 工程文档](https://engineering.fb.com/2026/09/23/security/private-processing-meta-ai-glasses/)
- Meta AI Sentry 精确主机见公开网页响应头和本次实机请求。它用于浏览器诊断和安全报告，无法据此判定是聊天页故障原因。统一策略同时覆盖一般社交流量与设备下载，实际传输和端到端覆盖待验证（6/10）。[Meta AI 网页扫描](https://whogetsmydata.com/website/meta.ai) · [Ray-Ban 官方说明](https://www.ray-ban.com/usa/c/frequently-asked-questions-ray-ban-meta-smart-glasses)
- 从主表迁移 10 条 Meta 规则，原两个 Instagram 入口由独立表的 instagram.com 后缀覆盖。主表 650 条，Meta 表 31 条，Anthropic 可选表 12 条。

## 2026-11-24 — Gemini Notebook Enterprise 和 Kiro 例行核查

- 新增 `notebook.cloud.google.com`、`notebook.cloud.google` 和 `notebooklm.cloud.google` 精确规则（9/10）。Google 官方说明从 11 月 16 日起分别迁移 Google Identity 与 Workforce Identity Federation 入口，并建议保留新旧地址。旧 `notebooklm.cloud.google.com` 已覆盖。Gemini Enterprise 内嵌路径使用共享 `vertexaisearch.cloud.google.com`，本轮不按整主机扩入。[Google 发布说明](https://docs.cloud.google.com/gemini/enterprise/docs/release-notes)
- 新增 Kiro 专用后缀 `kiro.aws.dev`（用途 9/10），Kiro 11 月 18 日版官方文档列为遥测用途；已有 `kiro.dev` 覆盖客户端认证、核心 API、更新和资产子域。保持 AWS 通用登录、CAPTCHA、插件仓库及付费平台的现有分流范围。[Kiro 网络文档](https://kiro.dev/docs/privacy-and-security/firewalls/)
- OpenAI 官方语音快照于 2026-11-24 读取成功，上游时间 `2026-11-16T01:33:53.175979+00:00`，411 个 IPv4 /32 与仓库逐项一致。主表 654 条，Anthropic 可选表 12 条，Meta 独立表 31 条。[OpenAI 语音 JSON](https://openai.com/chatgpt-voice.json)

## 2026-12-01 — 认证链、支付风控与 Meta 核心网络补齐

- **Google OAuth 与地区资格**：补入 `accounts.google.com`、`myaccount.google.com`、`oauth2.googleapis.com`、`oauthaccountmanager.googleapis.com`、`accountcapabilities-pa.googleapis.com`、`people-pa.googleapis.com`、`signaler-pa.clients6.google.com`、`alkaliapps-pa.clients6.google.com` 与 `recaptcha.net`，用于保证 Gemini / AI Studio / Antigravity 及第三方 AI「Continue with Google」登录和地区资格校验同一出口；刻意排除 `accounts.youtube.com`，保持 YouTube 视频分流独立性。
- **Stripe Radar 与 SSO / 验证码 / 地区锁**：由单一 `js.stripe.com` 扩展为 `stripe.com`、`stripe.network`（覆盖 `m.stripe.network` 反欺诈指纹与上报）；WorkOS（`workos.com`、`workoscdn.com`、`authkit.app`）、Arkose（`arkoselabs.com`）、Auth0（`openai.auth0.com`、`perplexity.auth0.com`）、Statsig（`featuregates.org`、`featureassets.org`、`statsigapi.net`、`prodregistryv2.org`）、LiveKit（`livekit.cloud`）与 US5 Datadog 遥测按服务登录/风控一致性纳入。
- **Apple Intelligence / 各服务遗漏与去重**：补入 Apple PCC 与 Siri 域名、`anysphere.inc`、`exafunction.com`、`pplx.com`、Google Labs/Stitch/IDX/Firebase Studio 及 X/Twitter 登录域名（移除被 `DOMAIN-SUFFIX,x.com` 覆盖的精确 `grok.x.com`）。主表共 685 条有效规则。
- **Meta 底层与 AS32934 裸 IP**：`Meta-Suite.list` 补入 `tfbnw.net`、`fbinfra.net`、`fbcdn.com`、`accountkit.com`、`llamameta.net`、`wit.ai`、`metaquest.com`、`workplace.com` 及 19 条 AS32934 官方 IPv4 `no-resolve` 网段，共 58 条有效规则。

## 2026-12-01 — 官方语音快照与 Anthropic 共享规则复核

- 2026-12-01 读取 OpenAI 官方 JSON。上游时间为 2026-11-24T19:31:46.967853+00:00，与上一版逐条比较，新增 33 个 IPv4 /32、无移除，语音快照共 444 个。保留 `no-resolve`；UDP 和代理线路的实际可用性仍需在客户端验证。[官方语音 JSON](https://openai.com/chatgpt-voice.json)
- `http-intake.logs.us5.datadoghq.com` 和 `browser-intake-us5-datadoghq.com` 是 Claude Code 官方列出的可选遥测主机（9/10）。从主表去除与 `Anthropic-Shared.list` 重复的两条。OpenAI 网络文档中的 `rum.browser-intake-datadoghq.com` 及主表其他 OpenAI 遥测条目保留。[Claude Code 网络文档](https://code.claude.com/docs/en/network-config) · [OpenAI 网络文档](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)
- 主表 716 条、Anthropic 可选表 12 条、Meta 独立表 58 条。普通 Bing 搜索精确规则仍未纳入，其他 Copilot 规则保持现状。

## 2026-12-08 — 语音与模型目录更新

- [OpenAI 官方语音 JSON](https://openai.com/chatgpt-voice.json)：2026-12-08 读取，上游时间 2026-12-08T00:33:20.149799+00:00；849 个唯一 IPv4 /32，增加 405 个，无移除。保留 no-resolve。
- [GitHub Copilot 官方允许列表](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) 2026-12-08 读取：Foundry Local 本地语音识别模型目录使用 ai.azure.com、api.catalog.azureml.ms、*.api.azureml.ms；增加两条精确规则和一条后缀。置信度 9/10，Azure 共享模型目录也可能服务其他应用；区域 Blob 下载账号仍待确定，未扩大整个 Blob 后缀。
- [v2fly 社区 OpenAI 清单](https://github.com/v2fly/domain-list-community/blob/3b638b55da25c985a89e9e00fe124030dea87eab/data/openai)（2026-12-05 提交快照，12-08 直接读取）：新增精确主机 o207216.ingest.us.sentry.io，社区标记为遥测/广告，实际客户端用途置信度 6/10，未验证运行时；只匹配此 Sentry 项目主机，不覆盖整个 Sentry。
- 官方 Claude 网络文档所列 Artifacts 共享库继续由现有规则覆盖；主表与可选表保持独立。Google Gemini 官方 12-03 更新清单中的普通搜索、YouTube、广告及通用分析域名暂不扩大，以免影响原有分流；其他未确认同名域名暂留候选。
- 主表 1125 条、Anthropic 可选 12 条、Meta 58 条；www.bing.com 精确规则已不存在。

## 2026-12-15 — 语音、登录、媒体及 WebSocket

- 12 月 15 日重新获取 [OpenAI 语音 JSON](https://openai.com/chatgpt-voice.json)。上游时间为 2026-12-11T18:32:40.905095+00:00。859 个唯一 IPv4 /32，较前版增 22、减 12。保持 no-resolve。
- [Claude Code 网络文档](https://code.claude.com/docs/en/network-config)及 [Claude Desktop 网络文档](https://code.claude.com/docs/en/desktop)均列出 hcaptcha.com 及其子域，供登录浏览器验证使用（9/10）。加入独立可选表。该后缀也涵盖其他使用 hCaptcha 的站点。已覆盖的 Cloudflare 精确主机和 Claude 核心域名沿用原规则。
- Google Cloud [Gemini Live 指南](https://docs.cloud.google.com/gemini/platform/models/live-api/start-manage-session)及 [Google Skills 源码](https://github.com/google/skills/blob/main/skills/cloud/gemini-live-api/references/client_server_messages.md)确认 us-central1-aiplatform.googleapis.com 和 europe-west4-aiplatform.googleapis.com 为区域 WebSocket 的已公开示例（9/10）。精确主机也匹配相应区域的 Vertex AI API。
- [Google Labs Stitch SDK 示例](https://github.com/google-labs-code/stitch-sdk/blob/main/README.md)直接使用 stitch.googleapis.com 作为 MCP 端点，[Stitch 文档](https://stitch.withgoogle.com/docs/mcp/setup)跳转至 stitch.google.com。两条均精确匹配（9/10）。
- [NotebookLM 社区开发者调查](https://github.com/teng-lin/notebooklm-py/blob/main/docs/android/live-session-static-evidence.md)（2026-10-24 至 25，12 月 15 日读取 blob e321e796a9695f548f514742b2784c6fe6fcfd6b）提供 Android 客户端 labstailwind.pa.googleapis.com 音频 gRPC 证据（8/10），精确匹配。
- [v2fly Google DeepMind 规则](https://github.com/v2fly/domain-list-community/blob/master/data/google-deepmind)（12 月 15 日读取 blob d90b672ab1fd785f2cb3da7703b02d2c6f972507）收录 appsgenaiserver-pa.clients.google.com、appsgenaiserver-pa.clients6.google.com 和 appsgenaiserver-pa.googleapis.com。用途归为 Gemini 的 Workspace 侧栏（社区证据，7/10），精确规则会覆盖各 Workspace 应用在这些主机上的侧栏请求。
- [Devin Desktop 官方 FAQ](https://docs.devin.ai/desktop/devin-desktop-faq)列出 Windsurf 更名后的 static.devin.ai、app.devin.ai、api.devin.ai 和 docs.devin.ai，分别用于桌面相关服务、会话及资源、API 和 ACP 实时 WebSocket、文档（9/10）。精确主机也服务同平台的 Devin 客户端。
- [Kiro Issue #12013](https://github.com/kirodotdev/Kiro/issues/12013)（2026-10-18，12 月 15 日复查）记录 Google 登录重定向使用 kiro-prod-us-east-1.auth.us-east-1.amazoncognito.com，与 [Kiro 官方网络文档](https://kiro.dev/docs/privacy-and-security/firewalls/)的第三方登录架构一致（9/10）。只纳入该租户主机。
- [Muse 社区路由核查](https://github.com/Ysan-one/shadowrocket-config/blob/main/docs/meta-routing-audit.md)（2026-09-21）读取公开页面 CSP，并列出 ecto1usercontent.com 与 meta-agents-apps.workers.dev。[独立社区配置](https://gist.github.com/luwa61780/8fe1ccc324e77b6511192ee684abdc93)（2026-11-16 更新）也收录两者。域名关联 8/10，实际请求及必需性 6/10。纳入后者的精确主机及前者的后缀；可能连同其他 Muse 内容和内嵌应用走同策略。
- [Grok Build 登录文档](https://docs.grok.com/x-subscription/sign-in-domains)确认 accounts.spacexsi.com 接替旧认证入口，用于 Cursor 后续品牌的登录（10/10）。此精确主机也承载使用同一身份系统的登录。
- [v2fly PR #4444](https://github.com/v2fly/domain-list-community/pull/4444)（2026-12-12 合并）增加 Antigravity 静态主机及 Android Studio Gemini、AI Studio 域名别名。antigravity.static.usercontent.goog 另有 [Google 开发者论坛](https://discuss.ai.google.dev/t/bug-mobile-web-scrollbar-jumps-on-closing-review-drawer-scrolls-to-top-and-when-upward-scrolling-triggers-older-message-loads/211730)资源加载证据（9/10）。aicode.clients6.google.com 有 PR 作者的访问观察（8/10）；aicode.clients.google.com 及三个 AI Studio 的 clients.google.com 别名有 PR 文件记录（用途 7/10）。各主机采用精确匹配。
- 12 月 15 日确认 [ai.studio](https://ai.studio/) 跳转至 AI Studio 官网（9/10）；纳入裸域，保留对其用户部署子域的独立分流。
- 主表 1156 条、Anthropic 可选表 13 条、Meta 独立表 60 条。复核 www.bing.com 精确规则仍缺席。

## 2026-12-17 — Apple 双层独立订阅（Apple-Proxy + Apple-Direct）

- **`Apple-Proxy.list`（`2026-12-17-apple-proxy-1`，59 条）**：综合 `AI-Suite.list` / `v2fly`（`apple-intelligence`、`apple-tvplus`、`formula1`）及 `NSRingo`（`TVKit v4.0.0`、`News v3.2.1`）实测主机清单，涵盖 Siri / Apple Intelligence / PCC、Apple TV+ 与体育直播（含 F1 / `umc-tempo-api.apple.com` / `linear.tv.apple.com` / `sports.apple.com` / `f1tv.com`）、Apple News / News+（含 `news-edge`、`news-sports-events`、`news-assets` 等）与 Apple Fitness+（`amp-api.fitness.apple.com`），并经 DNS 实测剔除无解析无效主机。
- **`Apple-Direct.list`（`2026-12-17-apple-direct-3`，59 条）**：依据 [Apple 官方企业网络产品主机文档](https://support.apple.com/en-us/101555)、Apple 官方 AS714 / AS6185 双栈路由宣告，并对照社区拆分的多份 Apple 规则集（AppleAccount / AppleID / AppleDev / Apple / AppleMedia / AppleMail / AppleFirmware / AppStore）逐条去重筛选；吸纳真实在用的短链/媒体/开发者域名、Akamai/Akadns/Edgekey 负载均衡 CNAME 以及官方 IPv4/IPv6 网段，剔除 WHOIS 商标抢注垃圾域名、非 Apple 公司的 `AppleDaily`、地区受限的 `apple.news` 与第三方统计主机。
- 在 Loon 中按顺序将 `Apple-Proxy.list`（美区代理）置于 `Apple-Direct.list`（`DIRECT`）之前，必要时对 WeatherKit / Maps / TestFlight 插件启用 `pin=true`。

## 2026-12-21 — 运营商漫游 WiFi Calling（Vodafone DE + UK）

- **`Vodafone-DE-WiFiCalling.list`（`2026-12-21-vodafone-de-vowifi-2`，9 条）与 `Vodafone-DE-WiFiCalling.lpx`**：
  - 依据 3GPP TS 23.003 MCC 262 命名规范（`mcc262.3gppnetwork.org`、`mcc262.pub.3gppnetwork.org`）、Vodafone Germany AS3209 核心/ePDG/权威 DNS 网段（`139.7.0.0/16`、`145.253.0.0/16`）与 CNAME 网关（`vodafone-ip.de`、`vodafone.de`），配合 Freifunk München（AS65093）德国本土无过滤 DoH（`doh.ffmuc.net`）解析地理敏感 ePDG 记录（10/10）。
  - 结合 iPhone 实机抓包补入 iOS TS.43 运营商鉴权后缀 `entitlement.vodafone.com`（实测 `de-prod.entitlement.vodafone.com:4445`）与 G+D eSIM ES9+ 精确端点 `sm-v4-018-a-gtm.pr.go-esim.com`（10/10），并在 `.lpx` 插件中注入 `real-ip`、`include-tun`、德国定向 `[Host]` DoH 与 `[MITM]` 排除项，防止证书校验异常。
- **`UK-WiFiCalling.list`（`2026-12-21-uk-vowifi-1`，3 条）**：覆盖 Telefonica UK（O2 / giffgaff）ePDG 网段 `31.94.0.0/16`、`87.194.0.0/16` 及全局兜底后缀 `3gppnetwork.org`（9/10），须排在德国等特定 MCC 规则集之后。

## 2026-12-22 — AI Agent、云端网关、ASN 扩容与仓库结构化整改

按最新范围将 Manus 和 Cue 保留在主表内正常维护，其他产品沿用原有来源限制。以下日期为核查日，分数评价用途证据，不代表每次都建立连接。

- **Manus / Cue / Grok Bot / Devin / Azure OpenAI**：
  - [Cue 账号说明](https://help.cue.im/en/articles/18457236-how-are-cue-and-manus-accounts-and-subscriptions-related)、[Manus API](https://open.manus.im/docs/v2/website)、[临时预览](https://help.manus.im/en/articles/11813687-what-can-i-do-if-my-temporary-deployment-link-has-expired)与[发布站点](https://help.manus.im/en/articles/16354507-service-change-overview-how-service-change-affects-your-webdev-projects-and-website)支持 `cue.im`、`manus.im`、`manus.ai`、`manus.computer`、`manus.space`（10/10）；[公开扫描](https://urlscan.io/result/01a18324-0b9d-716e-9941-705199a0791c/)与 [OverseasAI](https://github.com/viewer12/OverseasAI.list/blob/main/rule/Surge/OverseasAI/OverseasAI.list)（blob `53ca1244954fe127e413a413161cc8e2fef4e3fe`）支持 `manuscdn.com`（9/10）。
  - [grok.bot](https://grok.bot/)（10/10）、[Microsoft Foundry Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-studio/ai-services/concepts/endpoints)（`openai.azure.com`，10/10）、[Devin 官方部署指南](https://docs.devin.ai/enterprise/deployment/overview)（折叠为 `DOMAIN-SUFFIX,devin.ai`，9/10）。
- **Claude 云端网关与 Gemini 企业管理台**：
  - [Claude 网络说明](https://platform.claude.com/docs/en/api/ip-addresses)、[Google 托管入口](https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/anthropic-managed)、[AWS 美西](https://docs.aws.amazon.com/claude-platform/latest/userguide/making-requests.html)及[美东示例](https://aws.amazon.com/blogs/machine-learning/implementing-multi-environment-access-for-claude-platform-on-aws/)确认 `claude.googleapis.com` 与 `aws-external-anthropic.{us-east-1,us-west-2}.api.aws`（10/10）；[Gemini 企业管理台](https://antigravity.google/docs/enterprise)确认 `gemini.admin.google.com`（10/10）。五个单主机 `*.googleapis.com` 端点（`aisandbox-pa`、`robinfrontend-pa`、`geller-pa`、`generativelanguage`、`proactivebackend-pa`）规范为精确 `DOMAIN`。
- **可选媒体分流**：
  - [YouTube 播放记录](https://github.com/nukeop/nuclear/discussions/2218)与 [Instagram 开发者样本](https://github.com/dilame/instagram-private-api/issues/1518)支持独立拆分 `YouTube-Media.list`（1 条，`googlevideo.com`，9/10）与 `Instagram-Media.list`（2 条，`scontent*.cdninstagram.com`，9/10），须排在通用规则前。[Loon 规则语法](https://nsloon.app/docs/Rule/domain_rule/)
- **Apple / Meta 官方网段与全球 PoP 专有区校正**：
  - [Apple 企业网络 101555](https://support.apple.com/en-us/101555) 新增 `upload.appleschoolcontent.com`（10/10）。
  - [RIPE RIS AS714](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS714) 与 [AS32934](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS32934) 核查稳定持续宣告前缀（9/10）：`Apple-Direct.list` 补入 `57.102.0.0/15`、`2620:0:1b00::/48`、`2a01:b747::/32` 并将 `144.178.*` 连续段聚合为 `144.178.0.0/18`；`Meta-Suite.list` 补入 `163.77.132.0/23`、`163.77.136.0/23`、`163.77.160.0/20` 并将 `185.89.218.0/23` 扩展为 `185.89.216.0/22`。
  - `Apple-Direct.list` 保留 Apple 专有 Akamai 区域后缀（含新增 `swu-apple.com.akadns.net`、`apple.com.edgesuite.net`、`icloud.com.edgesuite.net`）以保证全球多地域 DNS PoP 均可直连；`Meta-Suite.list` 保留 Muse 专属租户后缀 `meta-agents-apps.workers.dev`；`AI-Suite.list` 保留 `livekit.cloud` 与 `arkoselabs.com` 后缀保障 ChatGPT 实时语音与人机验证同出口。
- **结构化整改（`2026-12-22-rectify-1`）**：
  - [OpenAI 语音 JSON](https://openai.com/chatgpt-voice.json) 复核仍为 `2026-12-11T18:32:40.905095+00:00`（859 个 IPv4 `/32`）。
  - 彻底清理 `AI-Suite.list` 尾部（IP 段之后）散落的 46 条临时域名并归并至 IP 段之上的规范厂商分组；`AI-Suite.list`（1171 条）与 `Apple-Proxy.list`（59 条）在 Apple Intelligence 分组实现 24 == 24 严格双向同步；全量 10 个 `.list` 确定性排序并接入 `AGENTS.md` 与 `scripts/validate_rules.py` 强制门禁。

## 2026-12-24 — 企业服务、Artifacts 与 iCloud

以下为官方用途证据。SHA-256 对应本次抓取的文档正文，评分不代表所有客户端都需要该连接。

- [Devin Desktop](https://docs.devin.ai/desktop/devin-desktop-faq) 企业登录、API、文档及会话使用专属后缀 `devinenterprise.com`，覆盖企业子域（10/10）。未将 macOS 应用名 Devin.app 当作域名。 SHA-256 `fa43ac2f145b57102049c02208f624d8e548b9eda6426287f471934acbc01501`。
- [Antigravity 网络要求](https://antigravity.google/docs/business/networking/) 精确匹配 `auth.cloud.google`、`sts.googleapis.com`（联合身份登录）及 `cloudresourcemanager.googleapis.com`（项目发现）。其他 Google Cloud 客户端访问相同主机也会走固定出口（10/10）。 SHA-256 `10b6c46a95b0d3196a2c64ff7e73965783333fcbf701f6ab2033b83455ab6d15`。
- [Claude Code 网络配置](https://code.claude.com/docs/en/network-config) 可选共享表精确匹配 `cdn.plot.ly`，供 Artifacts 加载图表脚本，也会匹配其他网站的同源请求（10/10）。 SHA-256 `9cbf8c370b289c6a98d060fd6731fb66d9d1b9b5149ae650598e6a44f508fb7e`。
- [Apple 101555](https://support.apple.com/en-us/101555) 直连专属后缀 `apple-livephotoskit.com`（iCloud）与 `apzones.com`（中国区 iCloud），覆盖对应子域（10/10）。 SHA-256 `34ea741872f727feea375a732820e1e942c1303282e8dcf655bfed8b0a07117a`。

## 2026-12-27 — Google AI Studio 与 Kiro 登录

- [v2fly/google-deepmind](https://github.com/v2fly/domain-list-community/commit/6f99e9d9e788135c0317326acc2c77e7fc33d728)（[PR 4536](https://github.com/v2fly/domain-list-community/pull/4536)）提供三个精确主机。`ai.dev` 实测 301 跳转至 https://aistudio.google.com/ （10/10）。`alkalimakersuiteapplets.pa.clients.google.com`、`alkalimakersuiteapplets.pa.clients6.google.com` 用于 AI Studio Applets（社区证据，8/10）。仅匹配指定主机，不扩大 Google 共享域。
- 2026-12-27 使用 https://dns.google/resolve 分别查询三个主机的 A、AAAA、CNAME。均有双栈地址，仅 clients 版本返回别名 `clients.l.google.com`，不收录共享别名。
- [Kiro 防火墙文档](https://kiro.dev/docs/privacy-and-security/firewalls/) 明列 `cognito-identity.us-east-1.amazonaws.com` 用于 Google / GitHub 联合登录（10/10）。精确匹配也会影响同一区域使用该 Cognito 服务的其他应用。未扩展 AWS WAF 整域。SHA-256 `e23c78161e0a1de60fe909d5fba9d1f69971dee17cf6691e8c425436c7bcbc68`。

## 2026-12-27 — Meta 客户端短链、地图/AR 依赖与三 ASN 双栈网段核查

- **Meta 客户端运营域名核验（Cloudflare DoH 活性确认，9/10）**：
  - 对照 [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/tree/master/data)（`facebook`、`messenger`、`oculus`）并通过 Cloudflare DoH 逐项验证解析指向 Meta `AS32934`（`57.144.x.x` / `157.240.x.x`）及官方 Akamai 专有入口，向 `Meta-Suite.list` 补入 `facebook-hardware.com`、`fb.gg`、`fbmessenger.com`、`fbsbx.net`、`fburl.com`、`fbwat.ch`、`mapillary.com`、`sparkar.com`、`oculusvr.com` 与精确主机 `DOMAIN,fbcdn-a.akamaihd.net`。
  - 核查 `v2fly` `data/meta-ai` 收录的 `vibes.ai` 解析至 Amazon `AS16509`（第三方实体），未予纳入。
- **Meta 官方三 ASN 双栈网段补齐（RIPE RIS + RIR WHOIS，10/10）**：
  - 核查 [RIPE RIS AS32934](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS32934)（Meta Platforms）、[AS63293](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS63293)（FACEBOOK-OFFNET 边缘缓存）与 [AS54115](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS54115)（FACEBOOK-CORP）及 RIR WHOIS 归属：将 `102.132.96.0/20` 扩展归并为 `102.132.96.0/19`（`FacebookSA-v4`），将 `129.134.0.0/17` 扩展归并为 `129.134.0.0/16`（`THEFA-3`），新增 `102.221.188.0/22`（`Facebook-Africa`）、`163.114.128.0/20`（`Facebook-Corp`）、`199.201.64.0/22`（`FACEBOOK-CORP`），并补入 4 条官方 IPv6 `no-resolve` 网段：`2620:0:1c00::/40`、`2620:10d:c090::/44`、`2a03:2880::/29`（`IE-FACEBOOK-201100822`）、`2c0f:ef78::/32`（`FacebookSA-v6`）。
  - `Meta-Suite.list` 升级至 `2026-12-27-meta-env-1`（80 条），与 `AI-Suite.list` 及 `Anthropic-Shared.list` 保持 0 重复。

## 2026-12-30 — Claude 与 Google AI 入口

- [v2fly Anthropic 清单](https://github.com/v2fly/domain-list-community/blob/4cd51a28285acfbbc095d6e1d92dd625b9e365f0/data/anthropic)（blob `a22014bbce13aa97e8b628ca9147f3fc37711449`）。[claude.new](https://claude.new/) 返回 302 至 Claude 新对话页（10/10），[claudepages.dev](https://claudepages.dev/) 返回 200 和 Claudepages 标识（9/10）。双栈地址为 [160.79.104.10](https://stat.ripe.net/data/prefix-overview/data.json?resource=160.79.104.10) 和 [2607:6bc0::10](https://stat.ripe.net/data/prefix-overview/data.json?resource=2607:6bc0::10)，均属 AS399358。只匹配两个入口，不扩展用户内容子域。
- [v2fly 变更 b577a43c23e331ffe862c910c028c9b80cae97a4](https://github.com/v2fly/domain-list-community/commit/b577a43c23e331ffe862c910c028c9b80cae97a4) 中的 [google.ai](https://google.ai/) 返回 301 至 Google 搜索 AI 模式（9/10）。[IPv4](https://stat.ripe.net/data/prefix-overview/data.json?resource=216.239.32.29) 与 [IPv6](https://stat.ripe.net/data/prefix-overview/data.json?resource=2001:4860:4802:32::1d) 均属 AS15169。仅匹配跳转入口，不接管通用搜索。
- 三个主机均以 [Google DoH](https://dns.google/resolve) 核查 A、AAAA、CNAME，均有双栈直答，无 CNAME。仅新增精确 DOMAIN。置信度针对归属和入口用途，未验证客户端必须同出口。
- [Voice JSON](https://openai.com/chatgpt-voice.json) 时间戳 2026-12-11T18:32:40.905095+00:00，859 个 IPv4 /32（+0 / −0）。AS399358 的 2607:6bc0:11::/48 未列入官方入站范围，暂不新增。
- 核查限制：Vertex Live 文档直连 403，改查索引；Stitch 产品页仅返回页面框架。GitHub 匿名 API 限流，改用授权接口。igcdn.com 的 DoH 查询返回 SERVFAIL，claudestudio.com 的 HTTPS 返回 522。均未据此删除规则。
