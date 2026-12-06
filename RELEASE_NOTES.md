# Ensemble v1.0

## EN

A multi-model production line combining ComfyUI and Agent capabilities — connect any model and automate the whole workflow. Nodes declare the capability they need; a router picks the model by tier; evaluation gates check every output and send failures back for rework instead of asking the user to re-roll. Models exchange typed artifacts, never chat history.

**What's in this release**

- Eight evaluation gates: 3D geometry, cross-vendor review, requirement contract, image, video, audio, music, world scene.
- Capability routing across performance / balanced / economy tiers, backed by a run ledger of pass rates and unit costs.
- Six-step text-to-asset-pack chain: requirement → contract → concept art → 3D mesh → showcase video → web page → delivery report.
- 38 models from 17 vendors, 19 connectors, nine templates, and a 21-tool standard-protocol server.

**Downloads**

| Platform | File |
| --- | --- |
| macOS (Apple Silicon) | Ensemble-0.27.4-arm64.dmg |
| Windows x64 installer | Ensemble-Setup-0.27.4-x64.exe |
| Windows x64 portable | Ensemble-0.27.4-win-x64.zip |

**Integrity check**

`SHA256SUMS.txt` + `verify.py` are attached: run `python verify.py <download_directory>`. `OK` per file means your copy is byte-identical to the published original. The builds are unsigned, so this does not verify authorship.

**Prerequisites**

The orchestration service runs locally and listens on localhost only. Keys and data stay on your machine. All model calls are real except sample tasks; steps without a key are listed before the run and the run stops. To preview without spending, append `/?autorun=1&mock=1&select=meshGate`. Windows builds are unsigned.

---

## 中文

一条结合了 ComfyUI 与 Agent 的多模型可接入自动生产线。节点只声明需要什么能力，由路由器按档位挑模型；评测闸门检查每个产出，不合格就带意见返工，而不是让用户反复重抽。模型之间传递带类型的产物，不传聊天记录。

**本版内容**

- 八类评测闸门：三维几何硬检查、跨厂商评审、需求契约、图像、视频、音频、音乐、世界场景。
- 性能 / 均衡 / 性价比三档能力路由，由记录通过率与单位成本的运行账本支撑。
- 六步文本到资产包链路：需求 → 契约 → 概念图 → 三维网格 → 展示视频 → 网页 → 交付报告。
- 17 家供应商的 38 个模型、19 个连接器、九套模板，以及含 21 个工具的标准协议服务端。

**下载**

| 平台 | 文件 |
| --- | --- |
| macOS (Apple Silicon) | Ensemble-0.27.4-arm64.dmg |
| Windows x64 安装版 | Ensemble-Setup-0.27.4-x64.exe |
| Windows x64 便携版 | Ensemble-0.27.4-win-x64.zip |

**完整性校验**

附件含 `SHA256SUMS.txt` 与 `verify.py`：运行 `python verify.py <下载目录>`。每个文件显示 `OK` 即表示与你下载到的原件逐字节一致。安装包未签名，此检查不验证作者身份。

**前提**

编排服务跑在本机，只监听 localhost，密钥与数据留在本地。除示例任务外一律真实调用；没配密钥的步骤会在开跑前列出来并停下。想免费预览可加 `/?autorun=1&mock=1&select=meshGate`。Windows 版未签名。
