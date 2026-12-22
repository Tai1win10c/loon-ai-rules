# Loon AI Suite

面向个人固定出口分流的 AI 服务远程规则集。首次发布：2026-10-27。

当前版本：**2026-12-22-agents-1**。有效规则 **1161 条**（新增 Manus、Cue、Grok Bot 入口和 Azure OpenAI，扩展 Devin）；详见 CHANGELOG.md。

范围：Manus 和 Cue 在主表内正常维护，其他中国来源 AI 继续排除，已移除 TRAE 及按项目来源口径移除的 Dify。Dify 有美国运营主体，此处按项目起源分类，不等同于公司注册地判断；来源说明见 SOURCES.md。

## 添加到 Loon

在 Loon 的远程/订阅规则中新增下列原始文件地址，并将策略选择为你已有的 IPRoyal-Chain：

https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/AI-Suite.list

规则文件不包含节点账号、密码或固定 IP；代理链仍由本地 Loon 配置管理。不要将 GitHub 的 blob 网页地址当作订阅地址。

将该订阅排在宽泛的 Google、Apple、Microsoft 及通用代理规则之前，并检查更高优先级规则是否抢先匹配。首次拉取后在 Loon 请求日志检查登录、对话、文件上传及语音的实际策略。启用 Loon 提供的订阅自动更新；仓库内容更新与客户端重新拉取是两个环节。

若已有同用途 AI Suite 订阅，建议记录原地址后替换其 URL，沿用 IPRoyal-Chain 策略，避免重复导入造成排查混乱。

Loon 官方订阅规则说明：https://nsloon.app/docs/Rule/sub_rule/

## 文件

| 文件 | 用途 |
| --- | --- |
| [AI-Suite.list](AI-Suite.list) | 可订阅规则，基于用户现用清单 |
| [Anthropic-Shared.list](Anthropic-Shared.list) | Anthropic 共享依赖补充（可选） |
| [Meta-Suite.list](Meta-Suite.list) | Meta AI、社交应用与设备的独立订阅 |
| [Apple-Proxy.list](Apple-Proxy.list) | Apple Intelligence / Siri AI 与锁区内容（Apple TV+、F1/体育直播、Apple News+、Fitness+）独立代理订阅 |
| [Apple-Direct.list](Apple-Direct.list) | Apple 全量非 AI 原生服务（APNs、iMessage、iCloud、App Store 及官方 IP 段）独立直连订阅 |
| [XiaoHongShu.list](XiaoHongShu.list) | 小红书 / RedNote 独立直连订阅 |
| [Vodafone-DE-WiFiCalling.list](Vodafone-DE-WiFiCalling.list) | 德国沃达丰（MCC 262 / MNC 02）漫游 WiFi Calling 远程规则集 |
| [UK-WiFiCalling.list](UK-WiFiCalling.list) | 英国 O2 / giffgaff（MCC 234）漫游 WiFi Calling 远程规则集 |
| [Vodafone-DE-WiFiCalling.lpx](Vodafone-DE-WiFiCalling.lpx) | 德国沃达丰漫游 WiFi Calling 底层增强插件（`real-ip`、`include-tun` 与德国定向 DoH） |
| [SOURCES.md](SOURCES.md) | 来源、核验状态和维护判据 |
| [CHANGELOG.md](CHANGELOG.md) | 每次变更原因与验证情况 |
| [scripts/validate_rules.py](scripts/validate_rules.py) | 规则语法、CIDR 规范化、跨表去重、计数同步、异常熔断与隐私脱敏校验脚本 |

## 可选媒体分流

两份订阅可分开启停。选用稳定、低成本、与固定出口同地区的代理，避免直连回退。建议先试 YouTube，再试 Instagram。无需改动已有 AI、Meta 订阅策略。

1. [YouTube-Media.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/YouTube-Media.list) 1 条。匹配 googlevideo.com 音视频、嵌入播放等，放在通用 Google 和 YouTube 订阅前。
2. [Instagram-Media.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Instagram-Media.list) 2 条。需要支持 DOMAIN-WILDCARD 的 Loon，放在 Meta-Suite 和其他社交订阅前。scontent 主机会同时传输视频、图片和头像，其他 CDN 仍可能消耗固定出口流量。

本地和插件规则优先于订阅。若已有本地 cdninstagram.com 后缀规则抢先匹配，可将上述两条媒体规则放在它之前并指定媒体策略。保留 Meta 表的原后缀作回退。不要将整个 fbcdn.net、instagram.com 或 youtube.com 指向媒体策略。

检查新连接：播放时观察 googlevideo.com 和 scontent-*.cdninstagram.com 的下载量与策略。确认 accounts.google.com、oauth2.googleapis.com、i.instagram.com、accountscenter.facebook.com 仍命中固定出口。YouTube 页面和 API 沿用原策略，若原本走其他出口，可另将 youtube.com 后缀和 youtubei.googleapis.com 精确主机指定到固定出口。平台仍能看到媒体出口，也可能参考设备定位。遇到播放报错或地区变化，停用对应媒体订阅并重连，若加了本地媒体规则也要停用。

## 每周维护

已在 ChatGPT 创建独立检查任务：每周二上午（Asia/Singapore，UTC+8），首次安排在 2026-11-03。它不是 GitHub Actions，也不意味着所有接口都能由程序自动发现。

- 主表保留 Manus 和 Cue，其他中国来源 AI 继续排除，不从社区聚合清单重新加入 TRAE、Dify 等已移除项目；共享基础设施不按此整域删除。
- 对全部已收录 AI 服务查询官方文档、GitHub 规则/源码/Issues/PR/提交、Reddit 和开发者用户公开分享；用户日志仅作为补充。
- 覆盖优先：有可追溯社区依据的候选可直接更新，无须等待官方确认；注明证据等级、共享影响和用途置信度。
- 用户已授权 Muse 的 Meta/Facebook/Instagram 共享依赖及其他 AI 的合理社区依赖；同类有据新增直接更新。可能破坏功能的删除或无边界全球 CDN 扩张仍需确认。
- 将官方网络清单和公开客户端日志的主机，与当前规则按精确域名和后缀覆盖比较。专项复核 Muse、Grok Bot、Manus 和 Cue 的云端虚拟机、客户端和连接器。例行检查包含登录、API、文件、WebSocket、语音、遥测和更新。
- 抓取失败保留现有规则并报告；不把未能核验写成“无变化”。
- 当前 GitHub 连接器可读，但写入返回权限不足；首次发布使用用户授权的浏览器完成。后续若连接器仍不可写，尝试已授权的浏览器；登录失效则报告阻塞，不承诺无人值守写入。
- **仅维护 Tai1win10c/loon-ai-rules，禁止修改账号下其他仓库。**

## 当前边界

首次发布继承用户规则，并非逐个平台全量复核。此次核实并补入 frontend-apps-multi-region.workos.com，依据 OpenAI 官方允许列表；其他来源状态见 SOURCES.md。

现有共享主机可能影响非 AI 服务流量。防火墙允许列表不能证明所有主机都必须同出口；规则集也不能保证未来新增域名、第三方请求或系统流量全部固定出口。

ChatGPT Voice 使用 2026-12-22 复核的 OpenAI 官方 JSON 快照（上游日期 2026-12-11 UTC），包含 859 个 IPv4 /32 目的地址。语音 UDP、IPv6、代理链稳定性需结合实际请求另行验证。

已完成规则文本检查和发布后回读一致性验证；用户设备上的 Loon 导入及端到端覆盖尚待实际验证。无永久完整性或零泄漏保证。

## 验证本地同步

手动更新 Loon 中该远程规则订阅，查看已下载规则是否包含：

```text
# Revision: 2026-12-22-agents-1
DOMAIN-SUFFIX,cue.im
DOMAIN-SUFFIX,manus.ai
DOMAIN,grok.bot
DOMAIN-SUFFIX,devin.ai
DOMAIN,us-central1-aiplatform.googleapis.com
```

若界面隐藏注释，可搜索 `DOMAIN,grok.bot` 或 `DOMAIN-SUFFIX,cue.im`。主表 1161 条，原订阅地址不变。

Meta 访问请启用下方的独立订阅。可用 `DOMAIN-SUFFIX,meta.ai` 核对 Meta 订阅内容。

本轮同步确认：搜索新增的 `claude.app`，并确认已无 `dify.ai`、`udify.app`、`trae.ai` 和 `traeapi.us` 规则。移除仅影响此 AI 远程规则集，不会自动阻断这些服务，也不保证其在本地其他规则中不再走代理。

## Anthropic 共享依赖补充

核心域名已在 AI-Suite.list 中。可按需启用独立补充文件 **Anthropic-Shared.list**，版本 **2026-12-15-anthropic-shared-1**，共 **13 条规则（12 条精确主机和 1 条 hCaptcha 后缀）**；主文件为 1161 条。该文件不独立替代主文件。

如需将这些共享请求也统一出口，在 Loon 中另加远程规则地址，并与主文件都绑定到同一个 IPRoyal-Chain 策略：

https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Anthropic-Shared.list

把此补充订阅放在可能抢先匹配这些主机的远程规则之前，并检查更高优先级本地规则；下载成功不等于实际命中，需看 Loon 请求详情。可搜索 cdn.jsdelivr.net 和 http-intake.logs.us5.datadoghq.com 确认下载内容。

### 是否必须统一所有请求出口

核心认证/API/内容连接一致最值得优先保证，现已覆盖官方列出的 Anthropic 核心主机。官方对启用组织 IP 允许列表的场景明确强调 bridge.claudeusercontent.com 与核心 API 同出口。公共字体、脚本 CDN、插件下载和遥测则不等于都被要求同出口；本次是根据用户偏好扩大覆盖，不作必需性承诺。

补充文件覆盖登录时的 hCaptcha 浏览器验证、Artifacts JS 库、可选遥测，以及 CLI 插件、安装、发行说明和更新主机。hCaptcha 后缀也会匹配其他应用的验证码请求。fonts.googleapis.com 和 fonts.gstatic.com 已在主文件，无须重复。

域名分流无法区分发起应用：github.com、raw.githubusercontent.com、registry.npmjs.org、storage.googleapis.com、cdnjs.cloudflare.com 等主机上的非 Claude 流量也会命中补充策略，可能包含大文件下载。精确 DOMAIN 不覆盖所有子域，也不会强制所有全球 CDN 走固定出口。仅启用主文件仍可保持核心 Anthropic 域名固定出口；补充文件可随时单独停用。

插件自选地址、第三方 MCP、外部 OAuth、用户输入的网址及特定 googlesource Gerrit 检出等仍可能产生额外请求；此补充不保证任意用法全链路同出口，也不约束 Anthropic 云端服务器自己发起的网络请求。无需为此修改手机证书或开启 HTTPS 解密。

来源：[Claude Code 官方网络要求](https://code.claude.com/docs/en/network-config)、[Desktop 官方网络要求](https://code.claude.com/docs/en/desktop)。

## 小红书 / RedNote 直连

在 Loon 的远程规则中单独订阅 [XiaoHongShu.list 原始文件](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/XiaoHongShu.list)，将策略设为 `DIRECT`。如果已订阅同用途的社区清单，可替换该订阅的地址。

规则按域名后缀覆盖小红书站点、API 和静态资源 CDN。更新后在 Safari 重新打开小红书，在 Loon 检查 `webapi.rednote.com:443` 的新请求是否命中此订阅并走 `DIRECT`。这份订阅与 AI Suite 分开绑定。

## Meta 独立订阅

Meta AI、Muse、AI 眼镜云端、Facebook、Messenger、Instagram、Threads、WhatsApp、Quest / Oculus / Horizon 与共享账号、核心传输域名及 AS32934 官方 IPv4 网段合计 **60 条**（版本 **2026-12-22-meta-1**）。此前主表里的 Meta 条目已迁移。原来只订阅主表的设备，请先添加并启用 Meta 订阅，再刷新主表。推荐将两份订阅绑定到同一 `IPRoyal-Chain`，Meta 订阅排在其他宽泛社交、CDN 或兜底规则之前。

https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Meta-Suite.list

未单独分流时，普通 Facebook、Instagram 视频、WhatsApp 媒体和 Quest 下载也可能走该策略。域名规则覆盖已知目标；语音/视频通话、固件和语言包的实际连接与速度需用设备请求记录确认。眼镜通过临时 Wi‑Fi 进行的本地传输仍由手机和眼镜处理。
启用后，普通 Facebook、Instagram 视频、WhatsApp 媒体和 Quest 下载也可能走该策略。域名规则覆盖已知目标；语音/视频通话、固件和语言包的实际连接与速度需用设备请求记录确认。眼镜通过临时 Wi‑Fi 进行的本地传输仍由手机和眼镜处理。

## Apple 双层分流（Proxy + Direct）

Apple 服务拆分为上下两层独立订阅，均由本仓库统一维护：

1. **[Apple-Proxy.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Apple-Proxy.list)**（版本 **2026-12-17-apple-proxy-1**，共 **59 条**规则，绑定固定美区代理策略，**必须排在 `Apple-Direct.list` 之前**）：覆盖 Apple Intelligence / Siri AI / Private Cloud Compute、Apple TV+ 与体育直播（Formula 1 / F1 / MLS / Apple Sports）、Apple News / News+ 以及 Apple Fitness+ 等中国大陆直连不可用或锁区的服务。
2. **[Apple-Direct.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Apple-Direct.list)**（版本 **2026-12-17-apple-direct-3**，共 **59 条**规范化规则，绑定 `DIRECT`，紧排在 `Apple-Proxy.list` 之后）：全面覆盖其余全部 Apple 原生服务（APNs 推送、iMessage / FaceTime、Apple ID、iCloud、App Store、系统更新、静态 CDN、开发者公证及 `17.0.0.0/8` 等双栈官方 IP 段），并刻意剔除商标抢注域名、地区锁定的 `apple.news` 与第三方统计域名。

```text
https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Apple-Proxy.list
https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Apple-Direct.list
```

如同时启用 WeatherKit / Maps（iRingo）或 TestFlight 插件，请在 Loon 中为对应插件开启 `pin=true` 以保持特定主机优先匹配。

## 运营商漫游 WiFi Calling 分流（Vodafone DE + UK）

针对境外漫游状态下的多卡 WiFi Calling（VoWiFi），将规则集与底层配置拆分为远程订阅 + 底层插件统一托管：

1. **[Vodafone-DE-WiFiCalling.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.list)**（版本 **2026-12-21-vodafone-de-vowifi-2**，共 **9 条**规范化规则，绑定既有 `德国自动策略`，**必须排在 `UK-WiFiCalling.list` 之前**）：覆盖德国慕尼黑纯净 DoH（`doh.ffmuc.net`）、德国 `MCC 262` 3GPP ePDG/IMS 后缀、`vodafone-ip.de`、`vodafone.de`、iOS TS.43 运营商鉴权（`entitlement.vodafone.com`，实测端点 `de-prod.entitlement.vodafone.com:4445`）、G+D eSIM ES9+（`sm-v4-018-a-gtm.pr.go-esim.com`）及 AS3209 网段（`139.7.0.0/16`、`145.253.0.0/16`）。
2. **[UK-WiFiCalling.list](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/UK-WiFiCalling.list)**（版本 **2026-12-21-uk-vowifi-1**，共 **3 条**规则，绑定 `英国自动策略`，紧排在 `Vodafone-DE-WiFiCalling.list` 之后）：覆盖英国 O2 / giffgaff 网段（`31.94.0.0/16`、`87.194.0.0/16`）与兜底后缀 `3gppnetwork.org`，消除本地 `[Rule]` 对远程规则的优先级遮蔽。
3. **[Vodafone-DE-WiFiCalling.lpx](https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.lpx)**（Loon V2 插件）：注入 `[General]` `real-ip`（避免 Fake-IP 导致机场远端 `1.1.1.1` 查询沃达丰权威 DNS 返回空应答）与 `include-tun`（强制接管 `139.7.0.0/16`、`145.253.0.0/16`），在 `[Host]` 定向德国慕尼黑无过滤 DoH（`https://doh.ffmuc.net/dns-query`），并在 `[MITM]` 排除 `*.entitlement.vodafone.com` 与 `sm-v4-018-a-gtm.pr.go-esim.com`。

```text
https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.list
https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/UK-WiFiCalling.list
https://raw.githubusercontent.com/Tai1win10c/loon-ai-rules/main/Vodafone-DE-WiFiCalling.lpx
```
