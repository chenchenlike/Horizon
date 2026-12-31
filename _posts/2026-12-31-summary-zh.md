---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: "zh"
---

{% raw %}
> 从 44 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [Cursor 发布官方插件规范与插件仓库](#item-tech-news-1) ⭐️ 8.0/10
2. [开源工具 nv-uefi-unlocker 实现 NVIDIA 显卡免改硬件开核](#item-tech-news-2) ⭐️ 8.0/10
3. [NIST 发布加密算法过渡指南及后量子密码迁移时间表](#item-tech-news-3) ⭐️ 8.0/10
4. [中国发布首个 L2 级辅助驾驶强制性国家标准，2027 年起实施](#item-tech-news-4) ⭐️ 8.0/10
5. [美国五机构联合推动后量子密码迁移，NIST 设定 2027 年禁用期限](#item-tech-news-5) ⭐️ 8.0/10
6. [OpenBMB 发布 VoxCPM2：无需分词器的多语言语音生成模型](#item-tech-news-6) ⭐️ 7.0/10
7. [Infiniflow RAGFlow：备受关注的智能体原生 RAG 引擎与上下文基础设施](#item-tech-news-7) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Cursor 发布官方插件规范与插件仓库](https://github.com/cursor/plugins) ⭐️ 8.0/10

Cursor 编辑器正式发布了其官方插件规范及初始插件仓库，该项目目前已在 GitHub 上开源。此举为开发者提供了构建和集成 AI 辅助编程功能的标准化接口，支持使用 TypeScript 进行开发。

github · cursor · 12月31日 03:17

**「背景」** Cursor 是一款基于 VS Code 构建的 AI 驱动代码编辑器，此前主要依赖内置的 AI 功能和部分兼容的 VS Code 扩展。此次发布的官方插件规范旨在通过更深度的集成，进一步扩展编辑器的 AI 自动化能力。

**「影响」** 开发者现在可以利用官方提供的规范开发定制化插件，从而在 Cursor 环境中实现更复杂的 AI 工作流集成，而无需完全依赖编辑器原生的功能更新。

**标签**: `#AI coding assistants`, `#Developer tools`, `#TypeScript`, `#Open source`

---

<a id="item-tech-news-2"></a>
### [开源工具 nv-uefi-unlocker 实现 NVIDIA 显卡免改硬件开核](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

开源项目 physicsdolphin/nv-uefi-unlocker 发布了一款基于 Rust 语言编写的 UEFI 预驱动工具，支持在 Windows、Linux 和 Hackintosh 等 EFI 启动系统上对多数 NVIDIA RTX 20、30、40 系列及 GTX 16 系列显卡进行固件级操作。该工具通过在 UEFI 阶段修改临时寄存器来唤醒被软屏蔽的计算单元，无需硬件改卡或刷写 VBIOS，断电后即可恢复原厂状态。社区实测表明，RTX 4050 移动版解锁后核心数增加 20% 达到 3072 个，跑分提升 13%，RTX 4080 和 RTX 4090 也能实现核心解锁。

github · physicsdolphin · 12月31日 03:17

**「背景信息」** GPU 厂商通常会对同一架构的芯片进行物理或软件层面的屏蔽，以区分不同的产品型号并控制市场定位。传统的开核通常需要复杂的硬件飞线修改或风险较高的 VBIOS 刷写，而此次工具通过绕过安全检查与固件机制在启动阶段实现动态解锁。

**「影响与建议」** 使用该工具无法绕过物理熔断且显存规格保持不变，同时需要用户调整安全启动（Secure Boot）设置，存在一定使用门槛和安全风险，因此仅建议硬核玩家尝试。

**标签**: `#GPU`, `#NVIDIA`, `#Firmware`, `#Reverse Engineering`, `#UEFI`

---

<a id="item-tech-news-3"></a>
### [NIST 发布加密算法过渡指南及后量子密码迁移时间表](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 8.0/10

NIST 更新了其加密算法过渡指南，设定了更为激进的后量子密码（PQC）迁移时间表。根据最新要求，RSA 和 P-384 及更大曲线的椭圆曲线加密算法将在 2028 年 12 月 31 日后被弃用，强制要求相关机构和系统向抗量子算法转型。

hackernews · jacobedawson · 12月30日 22:47 · [社区讨论](https://news.ycombinator.com/item?id=51125724)

**「背景」** NIST 自 2016 年起启动了后量子密码标准化项目，旨在评估并选定能够抵御未来量子计算机攻击的加密算法。该机构负责定期审查并批准加密算法、密钥长度及相关参数的合规性，并设定这些算法的弃用日期。

**「影响」** 受此政策影响的组织和开发者必须在 2028 年底前完成加密基础设施的升级，以避免使用被弃用的算法，这要求企业提前规划并实施向 NIST 标准化后量子算法的迁移。

**「社区讨论」** 社区成员对 2028 年的截止日期存在分歧，部分用户认为在当前技术快速演进的背景下，两年多的时间跨度过长，而另一些用户则猜测 NIST 可能发现了针对现有椭圆曲线算法的经典攻击手段，从而加速了迁移进程。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/NIST_Post-Quantum_Cryptography_Standardization">NIST Post - Quantum Cryptography Standardization - Wikipedia</a></li>
<li><a href="https://csrc.nist.gov/projects/crypto-transitions">Cryptographic Algorithm Transitions | CSRC</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#security`, `#post-quantum`, `#nist`, `#software engineering`

---

<a id="item-tech-news-4"></a>
### [中国发布首个 L2 级辅助驾驶强制性国家标准，2027 年起实施](https://www.cs.com.cn/ssgs/cj2020/2026/12/30/detail_2026123010062992.html) ⭐️ 8.0/10

中国国家市场监督管理总局发布了《智能网联汽车 组合驾驶辅助系统安全要求》（GB 47955—2026）强制性国家标准，该标准将于 2027 年 1 月 1 日起正式实施。新规将 L2 级组合驾驶辅助系统划分为基础单车道、基础多车道和领航驾驶辅助三类，并对驾驶员状态监测、人机交互及责任边界做出了明确规定。

telegram · zaihuapd · 12月30日 13:38

**「背景信息」** 此前中国在智能网联汽车领域多依赖行业推荐性标准或指导意见，缺乏针对 L2 级辅助驾驶系统的统一强制性技术规范。此次发布的 GB 47955—2026 是国内首个针对该级别驾驶辅助系统的强制性国家标准。

**「行业影响」** 汽车制造商需在 2027 年前完成产品合规性调整，特别是针对施工区域识别、环岛通行等典型道路场景的响应能力，以及符合标准要求的数据记录功能。此外，该标准明确了驾驶员与系统的责任边界，将直接影响未来辅助驾驶系统的设计逻辑与法律责任认定。

**标签**: `#automotive`, `#artificial intelligence`, `#regulation`, `#autonomous driving`, `#safety`

---

<a id="item-tech-news-5"></a>
### [美国五机构联合推动后量子密码迁移，NIST 设定 2027 年禁用期限](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

美国国家安全局等五家机构于 12 月 30 日发布联合声明，要求加速向后量子密码（PQC）迁移。NIST 同步更新指南，宣布小于 384 位的椭圆曲线算法（如 P-256 和 Ed25519）将于 2027 年 12 月 31 日后正式禁用，而 RSA 等算法则计划在 2028 年底弃用，并于 2032 年底全面禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景」** 随着量子计算技术的发展，传统非对称加密算法面临被量子计算机破解的风险。为了应对这一威胁，NIST 此前已启动后量子密码标准化进程，旨在通过部署抗量子算法保护敏感数据。

**「影响」** 相关组织和开发者需立即评估其加密基础设施，优先替换 DSA、Diffie-Hellman 组及配对密码等高风险算法，并确保在 2027 年底前完成对受限椭圆曲线算法的迁移，以符合最新的合规要求。

**标签**: `#cybersecurity`, `#post-quantum cryptography`, `#nist`, `#encryption`, `#compliance`

---

<a id="item-tech-news-6"></a>
### [OpenBMB 发布 VoxCPM2：无需分词器的多语言语音生成模型](https://github.com/OpenBMB/VoxCPM) ⭐️ 7.0/10

OpenBMB 推出了 VoxCPM2，这是一款无需分词器（Tokenizer-Free）的文本转语音（TTS）模型。该模型支持多语言语音生成、创意语音设计以及高保真的语音克隆功能。

github · OpenBMB · 12月31日 03:17

**「背景」** 传统的文本转语音模型通常依赖于分词器将文本转换为离散的标记序列，而 VoxCPM2 通过直接处理原始输入，旨在简化语音生成流程并提升生成质量。

**标签**: `#artificial intelligence`, `#speech generation`, `#open source`, `#machine learning`, `#audio`

---

<a id="item-tech-news-7"></a>
### [Infiniflow RAGFlow：备受关注的智能体原生 RAG 引擎与上下文基础设施](https://github.com/infiniflow/ragflow) ⭐️ 7.0/10

开源项目 Infiniflow/RAGFlow 是一个智能体原生数据库，其本质是一个检索增强生成（RAG）引擎，现已发展为上下文基础设施。该项目在 GitHub 上获得了高度关注，目前总 Star 数已达 97,272，单日新增 635 个 Star，并使用 Go 语言编写。

github · infiniflow · 12月31日 03:17

**「背景」** 检索增强生成（RAG）技术通过将大语言模型与外部知识库相结合，能够有效缓解模型幻觉并提供更准确的领域内回答。随着智能体应用的普及，传统的简单向量检索逐渐演变为更复杂的上下文基础设施，以支撑多步推理和深度数据检索。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#software engineering`

---
{% endraw %}
