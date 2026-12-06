# Ensemble

A multi-model production line that combines ComfyUI and Agent capabilities — connect any model and automate the whole workflow. Arrange Claude, GPT, Gemini, DeepSeek alongside Seedream, Tripo and Seedance on a single canvas into one chain. Every node is checked after it produces: if the result fails, it goes back with concrete feedback, or the next model takes over — until the output is deliverable.

What sets it apart from ordinary orchestration tools comes down to three things: output is gated, not re-rolled by hand; nodes declare only the capability they need, and a router picks the model by tier; models pass typed artifacts to each other, never chat history. Its most polished chain turns a piece of requirements text into a 3D asset pack ready for UE5, Unity or the web, with a promo clip and a delivery report.

## Core mechanisms

**Evaluation gates.** Any node can carry a gate. Three judgement types: hard rules (poly count, non-manifold edges, broken faces, bounding-box ratio, structural validity, unit tests — objective and reproducible), cross-vendor model review (a second vendor's model scores it, self-review by the same vendor is avoided), and human review. On failure: rework with feedback, switch to the next model, degrade, or stop for a human. Every verdict is written to a run ledger. Eight gates are built in: 3D geometry, cross-vendor review, requirement contract, image, video, audio, music, world scene.

**Capability routing.** A node does not hard-code a model; it declares the capability it needs. The router chooses among performance / balanced / economy tiers. Each gate verdict feeds the ledger, accumulating "this model's pass rate and unit cost on this kind of task" to inform the next choice. Cold start uses public leaderboards and price tables.

**Contract-based handoff.** Models exchange typed artifacts — requirement contract, image, 3D mesh, video, code, report, audio, world scene. Same contract in, same thing out: reproducible, cacheable, replaceable.

## A representative chain

Text to engine-ready asset pack in six steps: requirement → structured asset contract → multi-view concept art → 3D mesh → showcase video → web showcase page → delivery report. Each exit has its gate; a failure returns to that same step with exactly which rule failed and by how much. Reworks are capped, then the chain stops and waits for a human.

## Capabilities at a glance

- **Orchestration & governance** — 38 models across 17 vendors; pre-run budget estimate, per-node caps, resume from breakpoint, cost ledger, nine templates.
- **Ecosystem & connectors** — asset library (10 sources, 5 categories, licence normalisation), 19 connectors (Blender, UE5, Figma, CapCut, FFmpeg, Suno…), 12 team roles, and a standard-protocol server exposing 21 tools so an editor or terminal can call it.
- **Two ways to work** — canvas mode (split nodes, swap models, attach gates, rerun only the failed segment); one-sentence mode (describe the goal, the orchestrator proposes a graph for your confirmation, then applies and runs it).

## Demo videos

Full product walkthrough — click the cover to play (1:52):

[![Ensemble product film](docs/cover-ensemble.jpg)](https://github.com/KevinShavv/ensemble/releases/download/v1.0/Ensemble-promo-demo.mp4)

PasteSlot (copy-paste tool) trailer — click the cover to play (0:43):

[![PasteSlot trailer](docs/cover-pasteslot.jpg)](https://github.com/KevinShavv/ensemble/releases/download/v1.0/PasteSlot-promo-zh-1080p60.mp4)

Both files are also attached to the [v1.0 release](https://github.com/KevinShavv/ensemble/releases/tag/v1.0).

## Downloads — v1.0

| Platform | File |
| --- | --- |
| macOS (Apple Silicon) | `Ensemble-0.27.4-arm64.dmg` |
| Windows x64 installer | `Ensemble-Setup-0.27.4-x64.exe` |
| Windows x64 portable | `Ensemble-0.27.4-win-x64.zip` |

## Getting started

On macOS drag the app into Applications; on Windows run the installer or unzip the portable build. The menu opens the config file where you fill in your keys — restart to apply. With no proxy configured it follows the system proxy.

To preview without spending, append the demo parameter to the address: `/?autorun=1&mock=1&select=meshGate`. Without it, calls are real.

On first launch with no chat model available, a setup wizard opens: pick a platform, enter a key, then test and save. The test sends two real messages to confirm it works; failures are explained in plain language (wrong key, no balance, proxy needed).

## Integrity check

`SHA256SUMS.txt` holds the digest of every file in this release. Download `verify.py` alongside the files and run `python verify.py <download_directory>` — it prints `OK` per file and exits non-zero on any mismatch or missing file. This proves your download is byte-identical to the published original. It does **not** prove authorship: the builds are unsigned, so a repackaged binary from someone else is outside the scope of this check. Both directions were tested: genuine files pass, a tampered sample is reported as `MISMATCH` with exit code 1.

## Boundaries & prerequisites

- The orchestration service runs inside the app, listens on localhost only; keys and data stay local.
- Apart from sample tasks, all calls are real. Steps without a key are listed before the run starts and the run stops — no silent demo mode.
- Materials, motion and topology do not reach film or AAA standards. It sells a verifiable first draft, not a replacement for artists.
- Provenance metadata is preserved; generation labels and filing details must be completed before public release.
- Single user, single machine today — no cloud collaboration, seats or team quotas.

> Model, connector and node counts in this document reflect v0.27.2 and change in later versions.

---

# Ensemble（中文）

一条结合了 ComfyUI 与 Agent 的多模型可接入自动生产线。在一张画布上把 Claude、GPT、Gemini、DeepSeek，以及 Seedream、Tripo、Seedance 这类图像与 3D 模型编排成链路；每个节点产出后都要过检查，不合格就带着具体意见返工，或者换下一个模型重做，直到能交付为止。

它和一般编排工具的区别集中在三点：产物由闸门把关，而不是靠人重抽；节点只声明需要什么能力，由路由器按档位挑模型；模型之间传递带类型的产物，不传聊天记录。目前打磨最深的链路，是把一段需求文本变成能直接进 UE5、Unity 或网页的 3D 资产包，附带宣传短片与交付报告。

## 核心机制

**评测闸门。** 任何节点都能挂闸门，判定分硬规则、跨厂商模型评审、人工审核三种。硬规则是可计算的指标——面数上限、非流形边、破面、包围盒比例、结构合法性、单元测试；模型评审交给另一家厂商交叉打分，自动避开同厂商自评。不通过后带反馈返工、换模型、降级或转人工，判定记录写入运行账本。内置八类闸门：三维几何硬检查、跨厂商评审、需求契约、图像、视频、音频、音乐、世界场景。

**能力路由。** 节点不写死模型，只声明需要的能力。路由器在性能、均衡、性价比三档内挑选。每次闸门判定写入账本，累积成「某模型在某类任务上的通过率与单位成本」，反哺下一次选择。冷启动用公开榜单与价格表打底。

**契约式交接。** 模型间传递带类型的产物：需求契约、图像、3D 网格、视频、代码、报告、音频、世界场景。同样的契约进来，同样的东西出去，可复现、可缓存、可替换。

## 一条典型流程

文本到引擎可用资产包的六步链路：需求 → 结构化资产契约 → 多视角概念图 → 三维网格 → 展示视频 → 网页展示页 → 交付报告。每步出口都有对应闸门把关；不通过时带着具体哪条规则没过、差多少的意见回到同一步返工，返工次数有上限，到顶停下等人。

## 能力概览

- **编排与治理**：已登记 38 个模型、17 家供应商；执行前预算预估、节点级上限、断点续跑、费用账本、九套规范模板。
- **生态与接入**：资产库（10 来源、5 类资产，许可证归一）、19 个连接器（Blender、UE5、Figma、剪映、FFmpeg、Suno 等）、12 个团队角色、标准协议服务端（21 个工具，可被编辑器或终端调用）。
- **两种使用方式**：画布模式（可拆节点、换模型、挂闸门、只重跑出错段）；一句话模式（描述需求，总控提出图让你确认后执行）。

## 宣传视频

完整产品演示 —— 点击封面播放（1 分 52 秒）：

[![Ensemble 产品短片](docs/cover-ensemble.jpg)](https://github.com/KevinShavv/ensemble/releases/download/v1.0/Ensemble-promo-demo.mp4)

PasteSlot（复制粘贴工具）宣传片 —— 点击封面播放（43 秒）：

[![PasteSlot 宣传片](docs/cover-pasteslot.jpg)](https://github.com/KevinShavv/ensemble/releases/download/v1.0/PasteSlot-promo-zh-1080p60.mp4)

两个文件同时附在 [v1.0 Release](https://github.com/KevinShavv/ensemble/releases/tag/v1.0) 页面。

## 下载 · v1.0

| 平台 | 文件 |
| --- | --- |
| macOS (Apple Silicon) | `Ensemble-0.27.4-arm64.dmg` |
| Windows x64 安装版 | `Ensemble-Setup-0.27.4-x64.exe` |
| Windows x64 便携版 | `Ensemble-0.27.4-win-x64.zip` |

## 开始使用

macOS 把应用拖进「应用程序」即可；Windows 双击安装或解压便携版。菜单里可直接打开配置文件填写密钥，改完重启生效；未单独配置代理时自动跟随系统代理。

想先看效果又不想花钱，可在地址后加演示参数（`/?autorun=1&mock=1&select=meshGate`）；不加参数即真实调用。

首次打开且没有可用对话模型时，会自动弹出接入向导：选平台、填密钥、测试并保存。测试会真发两句话确认可用，失败会按原因说明（密钥不对、余额不足、需要代理等）。

## 完整性校验

`SHA256SUMS.txt` 列出了本版本每个文件的摘要。把 `verify.py` 连同文件一起下载，运行 `python verify.py <下载目录>`——每个文件会打印 `OK`，任何不匹配或缺失都会以非零码退出。这能证明你下载到的文件与发布的原件逐字节一致；它**不能**证明作者身份：安装包未签名，他人重新打包的二进制不在该检查的范围内。脚本做过双向测试：真实文件全部通过，篡改样本会被报为 `MISMATCH` 且退出码为 1。

## 边界与前提

- 编排服务跑在应用内部，只监听本机，密钥与数据留在本地，不上传云端。
- 除示例任务外一律真实调用模型；没配密钥的步骤会在开跑前列出来并停下，不会悄悄走演示模式。
- 材质、动作、拓扑精细度达不到影视与 3A 项目标准，定位是可验收的初稿，不替代美术。
- 产物保留来源元数据；生成内容标识与备案信息需在面向公众发布前补齐。
- 当前单人单机，暂无云端协作、多席位与团队配额。

> 文档中模型数量、连接器数量、节点数等具体数字对应 v0.27.2，后续版本会变化。
