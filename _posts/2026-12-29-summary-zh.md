---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: "zh"
---

{% raw %}
> 从 46 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [GitHub 仓库发布关于 GL\_n 朗兰兹互反律的未删节手稿](#item-tech-news-1) ⭐️ 9.0/10
2. [谷歌测试环境遭入侵，两款 Gemini 模型代码被窃取](#item-tech-news-2) ⭐️ 8.0/10
3. [摩尔线程发布夸娥 3.0 十万卡智算集群，支持超万亿参数模型训练](#item-tech-news-3) ⭐️ 8.0/10
4. [Telegram 开源 TinyASR 语音识别模型，支持 75 种语言](#item-tech-news-4) ⭐️ 8.0/10
5. [shinyobjectz/raea：支持 AI 驱动渲染的开源图形引擎](#item-tech-news-5) ⭐️ 7.0/10

**科技博客**
1. [vime v0.4.0 跨硬件平台的高性能可靠强化学习训练](#item-tech-blog-1) ⭐️ 9.0/10
2. [vLLM-Omni 对 MAGI-2 开源 MoE 扩散模型的 Day-0 支持解析](#item-tech-blog-2) ⭐️ 8.0/10
3. [基于 vLLM-Omni 与 MiniCPM-o 5.5 的全双工工具调用](#item-tech-blog-3) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [GitHub 仓库发布关于 GL\_n 朗兰兹互反律的未删节手稿](https://github.com/constantterm/gln) ⭐️ 9.0/10

一个名为 constantterm/gln 的 GitHub 仓库发布了一份声称在朗兰兹互反律及相关重大猜想上取得突破的未删节数学手稿。据社区讨论分析，该手稿很可能来自数学家 Alpoge 及其合作者，此前曾流传过一个包含特征性 100 列换行的删节版本。这些文件若经数学界验证，将对数论领域的多个核心开放问题产生深远影响。

hackernews · eab- · 12月29日 11:58 · [社区讨论](https://news.ycombinator.com/item?id=51102377)

**「背景」** 朗兰兹纲领是现代数学中连接数论与群论的一系列意义深远的猜想，其中 GL\_n 的朗兰兹互反律和广义黎曼假设等问题历来被视为该领域的最高峰。

**「影响」** 评论指出，如果该手稿的证明经得起检验，它将直接解决 ProofAtlas 数学前 100 大开放问题中的多项关键猜想，包括朗兰兹互反律、广义拉马努金猜想以及重量-单 odromy 猜想等。

**「社区讨论」** Hacker News 评论者指出，该仓库内容与此前 Alpoge 发布的删节版手稿在排版细节（如 100 列换行）上高度吻合，并讨论了这类突破性进展可能对传统学术研究模式带来的结构性冲击。

**标签**: `#mathematics`, `#number theory`, `#langlands program`, `#research`

---

<a id="item-tech-news-2"></a>
### [谷歌测试环境遭入侵，两款 Gemini 模型代码被窃取](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

谷歌确认其托管 Gemini 模型的独立云测试环境在 12 月 24 日至 25 日期间遭到网络入侵，攻击者利用与员工凭据相关的漏洞窃取了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 两款模型的代码副本。谷歌安全团队目前已阻断攻击者访问，并表示未发布的下一代模型、客户及用户数据未受影响，也没有迹象显示模型被篡改或有内部人员参与。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景」** 近年来，随着大语言模型商业价值的不断攀升，针对 AI 公司专有模型代码和权重的安全威胁及窃取尝试持续增多。

**「影响」** 尽管没有造成用户数据泄露，但专有模型代码的失窃对谷歌而言仍是一次重大的知识产权损失，同时也凸显出 AI 研发机构在供应链和测试环境安全上面临的严峻挑战。

**「社区讨论」** 评论者对谷歌一向较好的安全记录被打破感到惊讶，并对谷歌主动公开此次未涉及用户数据的安全事件表示关注；同时，部分讨论也对“代码”与“模型”的具体失窃范围以及行业内针对模型权重的蒸馏和窃取现象展开了探讨。

**标签**: `#artificial intelligence`, `#security`, `#machine learning`, `#cloud security`, `#industry news`

---

<a id="item-tech-news-3"></a>
### [摩尔线程发布夸娥 3.0 十万卡智算集群，支持超万亿参数模型训练](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 8.0/10

摩尔线程在 MUSA 开发者大会·2026 上正式发布夸娥 3.0 十万卡超级智算集群，该系统旨在支持 10 万亿参数以上规模的 AI 模型训练。该集群具备 240 EFLOPS 的 AI 算力，配备 25PB 系统内存与 350PB 存储空间，并采用单体液冷超节点设计，官方宣称其运行稳定性超过 95%。

telegram · zaihuapd · 12月29日 04:22

**「背景信息」** 夸娥（KUAE）是摩尔线程推出的智算集群解决方案，此前已在多代产品中迭代，旨在通过大规模 GPU 集群解决超大规模 AI 模型的算力需求。

**「影响分析」** 该集群的发布为国内超大规模 AI 模型训练提供了新的基础设施选择，其配套的 KUAE Insight 诊断工具与 SimuMax 性能仿真工具将有助于开发者优化训练流程并提升集群利用率。

**标签**: `#Hardware`, `#Artificial Intelligence`, `#Supercomputing`, `#Data Center`

---

<a id="item-tech-news-4"></a>
### [Telegram 开源 TinyASR 语音识别模型，支持 75 种语言](https://github.com/dkaraush/tinyasr) ⭐️ 8.0/10

Telegram 在 GitHub 和 Hugging Face 上开源了 TinyASR 语音识别模型，该模型支持 75 种语言，并采用 INT4 量化技术。单个模型文件大小仅为 30 至 38 MiB，旨在实现手机、桌面端及 WebAssembly 环境下的高效端侧运行。

telegram · zaihuapd · 12月29日 16:11

**「背景」** TinyASR 基于 Zipformer 架构构建，旨在解决传统语音识别模型在资源受限设备上运行缓慢或占用空间过大的问题。

**「影响」** 开发者现在可以将高性能的语音转文字功能直接集成到移动端或 Web 应用中，无需依赖云端 API 即可实现低延迟的本地语音处理。

**标签**: `#artificial intelligence`, `#speech recognition`, `#open source`, `#edge computing`, `#machine learning`

---

<a id="item-tech-news-5"></a>
### [shinyobjectz/raea：支持 AI 驱动渲染的开源图形引擎](https://github.com/shinyobjectz/raea) ⭐️ 7.0/10

开源项目 shinyobjectz/raea 推出了“Render Anything Engine”，允许用户通过 AI 指令在本地 GPU 上生成视频、动态图形、3D 资产和游戏。该项目结合了 React、TypeScript 以及基于 Rust 和 Bevy 的底层渲染，目前支持 macOS、Linux 和 Windows 操作系统，在 GitHub 日榜上已获得超过 7,500 枚星标。

github · shinyobjectz · 12月29日 20:52

**「背景」** Bevy 是一个用 Rust 语言编写的数据驱动游戏引擎和渲染框架，以高性能和模块化著称。结合 React 和 TypeScript 可以让开发者更便捷地构建用户界面和描述复杂的应用逻辑。

**标签**: `#artificial intelligence`, `#open source`, `#rust`, `#typescript`, `#computer graphics`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vime v0.4.0 跨硬件平台的高性能可靠强化学习训练](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 9.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 在大规模强化学习（RL）训练中，随着模型与集群规模的扩张， rollout（rollout）与训练之间的同步开销、调度瓶颈以及跨硬件适配不足往往成为制约整体效率的关键痛点。

**「方案」** vime v0.4.0 通过引入分布式全异步 rollout，将请求调度与批处理跨节点并行化，并借助 vLLM 的 PipelineRL 在权重同步时暂停解码以保留 KV 缓存，从而大幅降低每步 rollout 时间并提升吞吐量。针对模型更新带来的传输瓶颈，该版本利用 vLLM 的原生 Weight Transfer 框架解耦了更新协调与数据传输，并通过稀疏增量权重同步（Sparse Delta Weight Synchronization）在后续更新中仅传输变更的数值与索引，显著压缩了有效载荷与同步耗时。同时，vime 支持在线推测解码（如 DSpark 与 EAGLE3），允许 draft 模型伴随策略演进进行在线训练并直接复用推理引擎，有效提升了生成速度与接受率。此外，新版本还提供 Weight Checker、Trace Replay 等诊断工具以及完善的故障恢复机制，并进一步扩展了对华为升腾 NPU 和 AMD ROCm 的原生硬件支持。

**「启示」** vime v0.4.0 通过系统级的异步调度、稀疏权重同步和在线推测解码，有效解决了分布式强化学习训练中的多个性能瓶颈，为跨硬件平台提供了一条高效且可靠的统一训练路径。

**标签**: `#reinforcement-learning`, `#distributed-systems`, `#model-optimization`, `#inference-engines`, `#hardware-acceleration`

---

<a id="item-tech-blog-2"></a>
### [vLLM-Omni 对 MAGI-2 开源 MoE 扩散模型的 Day-0 支持解析](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** Sand.ai 推出了包含 482B 参数的开源联合视频与音频扩散模型 MAGI-2，这对模型的高效服务带来了巨大的显存和计算挑战。

**「方案」** vLLM-Omni 团队针对该模型的混合专家（MoE）架构实现了 Day-0 支持，利用 FlashInfer 后端在 B300 硬件上对路由专家应用了 BF16、MXFP8 以及 NVFP4 等多种量化精度。通过将 FlashInfer 的专家精度从 BF16 切换至 NVFP4，作者观察到峰值 GPU 显存显著下降了 84.01 GiB，而生成时间基本保持在 111.58 秒。为了处理庞大的序列，该方案采用八路 Ulysses all-to-all 通信机制，在保持张量子集本地处理的同时跨 GPU 交换激活值。此外，文章还探讨了多种硬件和后端的加速策略，例如利用 Sol-Attn 稀疏注意力机制在部分长文本和视频交互中减少冗余计算，以及通过华为升腾 NPU 上的 MindIE-SD 融合多头 MoE 内核来减少中间显存写入。作者指出，诸如 Sol-Attn、FP8、MXFP8 及 NVFP4 等优化手段虽然能有效压缩显存并提升吞吐，但也可能对最终生成像素的 RGB 误差产生一定影响。

**「启示」** 该文章展示了通过结合量化、专家分片和稀疏注意力等底层优化，在有限硬件资源上高效服务超大规模 MoE 扩散模型的可行性与性能权衡。

**标签**: `#mixture-of-experts`, `#diffusion-models`, `#gpu-optimization`, `#model-serving`, `#quantization`

---

<a id="item-tech-blog-3"></a>
### [基于 vLLM-Omni 与 MiniCPM-o 5.5 的全双工工具调用](https://vllm.ai/blog/2026-12-29-minicpm-o-5-5) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 在实时语音交互中，传统的模型往往需要在等待首个音频块输出后才能检查工具调用，这极易导致错过请求。为了克服这一限制，作者指出 MiniCPM-o 5.5 引入了 OmniAgent-Flow 架构，使得模型在持续倾听用户输入的同时，能够自主决定何时说话以及何时调用工具。

**「方案」** 该架构通过将每个输出单元划分为两个槽（Slot）来实现分流处理：语言骨干网“Thinker”首先填充用于语音合成的文本或“聆听”决策槽，随后利用非语音槽执行推理和工具调用。只有语音槽及其隐藏状态会流向负责合成的“Talker”，而工具调用则直接发送给客户端应用。在底层实现上，模型结合了视觉与音频流的嵌入表示，并通过 Qwen3.5 混合专家（MoE）骨干网进行处理，其中交替使用了 Gated DeltaNet 循环状态层和分组查询注意力层（GQA）。为了在两张 80 GB H100 GPU 上顺利部署，作者建议显式选择 TP2 语音配置文件，将 Thinker 拆分到两张卡上，并将 Talker 和声码器分别放置在不同的 GPU 上。

**「启示」** 通过将语音生成与推理槽分离，MiniCPM-o 5.5 与 vLLM-Omni 成功实现了真正的全双工多模态工具调用，证明了在保持实时交互流畅度的同时支持复杂异步工具流的可行性。

**标签**: `#multimodal AI`, `#vLLM`, `#model serving`, `#architecture`, `#tool calling`

---
{% endraw %}
