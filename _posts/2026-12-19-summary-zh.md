---
layout: default
title: "Horizon Summary: 2026-12-19 (ZH)"
date: 2026-12-19
lang: zh
---

> 从 63 条内容中筛选出 16 条重要资讯。

---

**科技新闻**
1. [Anthropic 的验证 Rattle 解析器中发现三个漏洞](#item-tech-news-1) ⭐️ 8.0/10
2. [CockroachDB 将对新版本实行闭源](#item-tech-news-2) ⭐️ 8.0/10
3. [Chonk.cpp 实现单 RTX 3090 运行 Mistral 5 Nano 达 107.9 tok/s](#item-tech-news-3) ⭐️ 8.0/10
4. [Anthropic 开源 Rust 风格的依赖类型研究语言 Rattle](#item-tech-news-4) ⭐️ 8.0/10
5. [Libjpeg-Turbo 维护者就长期开源项目的可持续发展与资金支持发出公开讨论](#item-tech-news-5) ⭐️ 8.0/10
6. [清华博士后张凯羿借助 AI 称找到椭圆曲线离散对数经典算法](#item-tech-news-6) ⭐️ 8.0/10
7. [GTA VI 实现 Linux 下 30 FPS 可玩](#item-tech-news-7) ⭐️ 7.0/10
8. [使用全新 LiteRT 加速器在桌面上更快速运行 Gemma](#item-tech-news-8) ⭐️ 7.0/10
9. [Git 正在筹备 3.0 版本发布并计划默认启用 SHA-256](#item-tech-news-9) ⭐️ 7.0/10
10. [Basalt 0.9.0 发布，支持无损 Mistral 5 Nano 与新硬件优化](#item-tech-news-10) ⭐️ 7.0/10
11. [华为目标 2027 年 AI 芯片出货超 200 万颗](#item-tech-news-11) ⭐️ 7.0/10
12. [英伟达要求云客户核查下游并上报疑似出口管制违规](#item-tech-news-12) ⭐️ 7.0/10

**财经新闻**
1. [美联储威廉姆斯称人工智能驱动的通货膨胀或需更高利率](#item-finance-news-1) ⭐️ 9.0/10
2. [美联储考虑调整利率“点阵图”与沟通机制](#item-finance-news-2) ⭐️ 8.0/10
3. [英伟达向海外云服务商提出服务器分成新模式](#item-finance-news-3) ⭐️ 8.0/10
4. [美军士兵因利用机密信息在预测市场获利被判电汇欺诈罪](#item-finance-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anthropic 的验证 Rattle 解析器中发现三个漏洞](https://modulovalue.com/blog/bugs-in-a-verified-parser/) ⭐️ 8.0/10

一项安全分析在 Anthropic 的验证 Rattle 解析器中发现了三个漏洞。该事件突显了在软件开发中应用形式化验证所面临的复杂性与规范定义挑战。

hackernews · modulovalue · 12月18日 23:17 · [社区讨论](https://news.ycombinator.com/item?id=50958822)

**「背景」** 形式化验证旨在通过数学方法证明软件代码满足特定的正确性规范，但在实际软件工程中，编写精确且全面覆盖所有边界条件的规范往往比数学定理证明更加复杂和困难。

**「社区讨论」** 评论者指出，与数学定理相比，软件正确性的规范定义更加庞大且主观，容易在规范本身引入漏洞。另有观点认为，由代码或提示词生成的规范本质上属于验证手段而非严格的形式化证明，无法完全保证形式化意图的准确性。

**标签**: `#formal verification`, `#parsers`, `#software engineering`, `#security`

---

<a id="item-tech-news-2"></a>
### [CockroachDB 将对新版本实行闭源](https://www.cockroachlabs.com/blog/source-code-protection/) ⭐️ 8.0/10

Cockroach Labs 宣布将关闭 CockroachDB 新版本的源代码，不再采用开放源码的授权模式。这一重大调整引发了行业广泛讨论，并促使社区及企业开始审视其开源生态与后续的分支（Fork）维护策略。

hackernews · aghuang · 12月18日 20:50 · [社区讨论](https://news.ycombinator.com/item?id=50957123)

**「背景」** Cockroach Labs 此前曾多次调整其开源和自托管软件的授权策略，以应对商业化压力及大型云服务商对软件的使用模式。

**「社区讨论」** 评论区讨论了此前版本的授权历史以及各大科技公司维护自家分支的现状，例如 Oxide 和 Cloudflare 的相关动作。此外，部分评论员还就通过闭源来防止逆向工程在 AI 时代的效果展开了辩论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://techcrunch.com/2024/08/15/cockroach-labs-shakes-up-its-licensing-to-force-bigger-companies-to-pay/">Cockroach Labs shakes up its licensing to force bigger... | TechCrunch</a></li>
<li><a href="https://siliconangle.com/2024/08/15/cockroach-labs-changes-self-hosting-license-single-enterprise-model/">Cockroach Labs changes its self-hosting license to... - SiliconANGLE</a></li>
<li><a href="https://www.opensourceforu.com/2019/06/cockroach-labs-changes-its-licensing-strategy-adopts-permissive-version-of-business-source-license/">Cockroach Labs Adopts Permissive Version of Business Source ...</a></li>

</ul>
</details>

**标签**: `#databases`, `#open-source`, `#licensing`, `#distributed-systems`, `#industry-news`

---

<a id="item-tech-news-3"></a>
### [Chonk.cpp 实现单 RTX 3090 运行 Mistral 5 Nano 达 107.9 tok/s](https://github.com/V3sr/chonk.cpp) ⭐️ 8.0/10

开发者 V3sr 推出了开源项目 chonk.cpp，实现了在单张 RTX 3090 显卡上对 95B 参数规模的 Mistral 5 Nano 模型进行高效推理，速度最高可达每秒 107.9 个 Token。在后续发布的 v1.1 版本中，作者报告在使用 Q8\_0 量化和 MTP-2 的情况下，32K 上下文的预填充速度达到 1,625.37 tok/s，解码速度为 79.33 tok/s。

hackernews · V3sr · 12月18日 19:57 · [社区讨论](https://news.ycombinator.com/item?id=50956530)

**「背景」** 在大语言模型推理中，受限于消费级 GPU 的显存容量和带宽，运行超大参数量模型（如 95B）通常需要复杂的量化技术或多卡并行支持。在单张显卡上实现高吞吐量推理需要对底层计算和显存管理进行极致的性能优化。

**「社区讨论」** 评论区用户分享了各自的实测数据，例如有用户在 RTX 4090 上获得了 70 tokens/sec 的速度，也有用户讨论了在不同硬件配置（如多卡或 AMD 显卡）上的运行可行性。同时，部分用户对该大模型的实际应用体验以及是否支持系统内存卸载等特性表达了关注。

**标签**: `#Artificial Intelligence`, `#Large Language Models`, `#Hardware`, `#Open Source`, `#Performance Optimization`

---

<a id="item-tech-news-4"></a>
### [Anthropic 开源 Rust 风格的依赖类型研究语言 Rattle](https://github.com/anthropics/rattle) ⭐️ 8.0/10

Anthropic 研究人员在 GitHub 开源了一款名为 Rattle 的 Rust 风格依赖类型语言，目前该项目作为研究预览版发布，采用 Apache 2.0 许可证，官方明确表示不进行维护也不接受外部贡献。该语言主打端到端验证，可直接验证至目标处理器上运行的可执行字节，并设定了调试构建比 Rust 快 10 倍、增量模式下修改到生成二进制耗时不到 100 毫秒的目标。

hackernews · guybedo · 12月18日 16:15 · [社区讨论](https://news.ycombinator.com/item?id=50953345)

**「背景」** 在软件工程和编程语言设计中，依赖类型（Dependent Types）允许类型依赖于值，从而在编译期提供更强大的形式化验证能力。长期以来，诸如 CompCert 等项目一直在探索如何对编译器及生成的目标代码进行严格的数学验证。

**「社区讨论」** 项目联合作者确认 Rattle 是一项早期研究产物，旨在分享理念并寻求反馈。社区成员讨论认为，该语言可能反映了 Anthropic 试图利用 AI 模型快速重写依赖并扩展形式化验证以确保安全性的努力，不过也有开发者指出，目前其精炼定理的文档仍存在大量不支持的示例，导致其形式化验证的实际适用性难以评估。

**标签**: `#artificial intelligence`, `#software engineering`, `#programming languages`, `#compilers`, `#research`

---

<a id="item-tech-news-5"></a>
### [Libjpeg-Turbo 维护者就长期开源项目的可持续发展与资金支持发出公开讨论](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) ⭐️ 8.0/10

Libjpeg-Turbo 的长期维护者在 GitHub 讨论中指出，该核心开源项目面临严重的资金危机与可持续发展困境，并向依赖它的企业公开征询支持。讨论聚焦于长期独立维护者缺乏财务回报以及由此导致的精疲力竭问题，引发了对关键开源基础设施商业资助模式的反思。

hackernews · Y-bar · 12月18日 14:18 · [社区讨论](https://news.ycombinator.com/item?id=50951802)

**「背景」** Libjpeg-Turbo 是一个广泛应用于各大浏览器、操作系统及图像处理软件的高性能 JPEG 图像编解码库。许多关键的底层开源基础设施长期依赖极少数核心维护者进行维护，缺乏稳定的企业资助和可持续的商业支持模型。

**「社区讨论」** 评论者认为该讨论清晰地揭示了开源维护的困境，并建议维护者在遭遇职业倦怠前尽早选择放弃无偿维护或转向付费模式。部分用户提出未来开源项目可能会转向限制外部贡献、将测试套件私有化或采用类似 SQLite 的商业赞助模式。

**标签**: `#open source`, `#software engineering`, `#maintenance`, `#security`

---

<a id="item-tech-news-6"></a>
### [清华博士后张凯羿借助 AI 称找到椭圆曲线离散对数经典算法](https://www.kaiyizhang.com/articles/discrete-logarithms.html) ⭐️ 8.0/10

清华大学博士后张凯羿发表了一份 37 页的预印本论文，声称借助 GPT-6.3 Astra 找到了一种求解椭圆曲线离散对数问题的经典算法，且无需依赖量子计算。作者标注论文主要由 AI 生成，发布时未经人类核查与理解，Lean 4 形式化证明仅覆盖了算法存在性，未覆盖具体的计算量估算。张凯羿初步估算该算法在 256 位椭圆曲线上需约 2^151 次运算，高于传统方法的 2^128 次，完整结论目前仍等待学术界独立验证。

telegram · zaihuapd · 12月18日 11:28

**「背景」** 椭圆曲线离散对数问题是现代密码学（如椭圆曲线密码学 ECC）的核心数学难题之一，传统上认为在经典计算机上难以高效求解，通常需要借助量子计算机和秀尔算法。形式化证明则是指使用计算机软件（如 Lean 4）对数学定理的逻辑正确性进行严格验证。

**「影响」** 尽管该新算法的计算复杂度高于传统方法且尚未完全核实，但其探讨了利用人工智能辅助攻克长期数学与密码学难题的可能性，相关结论与形式化证明仍需密码学界进一步审查。

**标签**: `#artificial intelligence`, `#cryptography`, `#mathematics`, `#formal verification`, `#research`

---

<a id="item-tech-news-7"></a>
### [GTA VI 实现 Linux 下 30 FPS 可玩](https://portwatch-vi.xyz/) ⭐️ 7.0/10

在官方可执行文件发布后仅 25 天，一项借助 AI 辅助协作的软件工程项目已使《GTA VI》在 Linux 系统上达到了 30 FPS 的可玩状态。该进展展示了在跨平台运行未在 PC 发行的游戏方面取得的迅速技术突破。

hackernews · notfried · 12月18日 21:47 · [社区讨论](https://news.ycombinator.com/item?id=50957790)

**「背景」** 长期以来，主机平台的独占大作在移植或通过翻译层及模拟器在 Linux 等非原生平台运行时尚需克服巨大的兼容性与性能障碍。

**「影响」** 这一进展表明，AI 辅助的大规模软件工程正在显著加速复杂系统的逆向与兼容性开发，对传统游戏发行和跨平台移植周期的认知带来了挑战。

**「社区讨论」** 评论者对该项目的推进速度和 AI 辅助开发的效能表示惊叹，认为其对专业软件开发者具有重要参考价值；但也有人指出追踪网站的视觉设计较为单调，且缺乏 1% 最低帧率等更能体现实际流畅度的性能指标。

**标签**: `#Linux`, `#Gaming`, `#Software Engineering`, `#AI-Assisted Development`

---

<a id="item-tech-news-8"></a>
### [使用全新 LiteRT 加速器在桌面上更快速运行 Gemma](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) ⭐️ 7.0/10

Google 推出的全新 LiteRT 加速器能够显著提升在桌面硬件上运行 Gemma 模型时的执行速度并降低能耗。独立测试表明，在配有 M4 Pro 的 MacBook Pro 上使用 Apple Neural Engine 运行 Gemma 4 E2B 模型进行文档摘要时，速度提升了 1.5 倍，能耗减少了 13.2 倍。

hackernews · xnx · 12月18日 14:57 · [社区讨论](https://news.ycombinator.com/item?id=50952346)

**「背景」** LiteRT 是 Google AI Edge 推出的端侧推理运行时，此前主要用于在移动和边缘设备上高效执行机器学习模型。

**「影响」** 开发者和消费者现在可以在日常桌面硬件上更高效地本地运行中小型大语言模型，并大幅减少电量消耗，这使得在手机和笔记本等边缘设备上进行实用化本地 AI 部署变得更加可行。

**「社区讨论」** 评论者对 LiteRT 在预填充阶段表现出的惊人能效表示赞赏，并指出这类针对特定硬件（如 NPU）的优化让本地运行实用的小型模型变得真正可行。不过，也有部分用户开始好奇下一代模型何时发布。

<details><summary>参考链接</summary>
<ul>
<li>Run Gemma 4 faster on desktop with new LiteRT accelerators — wpnews</li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#hardware acceleration`, `#edge computing`, `#software optimization`

---

<a id="item-tech-news-9"></a>
### [Git 正在筹备 3.0 版本发布并计划默认启用 SHA-256](https://lwn.net/Articles/1113183/) ⭐️ 7.0/10

Git 维护者 Junio C. Hamano 于 12 月 15 日发布了 Git v2.98.0 的第二个候选版本。该版本包含多项新功能，并纳入了为计划中的 3.0 版本做准备的大量前期工作。其中一项核心规划是将 SHA-256 哈希算法设为默认值，这是一个生态系统可能尚未完全准备好的重大变更。

rss · LWN.net · 12月18日 14:53

**「背景」** 长期以来，Git 默认使用 SHA-1 哈希算法来标识对象，但由于其存在碰撞漏洞，社区一直在逐步推进向抗碰撞能力更强的 SHA-256 过渡。

**「影响」** 随着 Git 3.0 将默认哈希算法变更为 SHA-256，下游工具、托管服务和现有仓库工作流将需要提前评估兼容性以应对升级带来的影响。

**标签**: `#Git`, `#Version Control`, `#Software Engineering`, `#Open Source`

---

<a id="item-tech-news-10"></a>
### [Basalt 0.9.0 发布，支持无损 Mistral 5 Nano 与新硬件优化](https://www.reddit.com/r/LocalLLaMA/comments/1yo18c2/) ⭐️ 7.0/10

Basalt 0.9.0 版本现已发布，引入了针对 Mistral 5 Nano 预览版的 MXFP4 与 MXFP8 无损量化方案。在配备 128GB RAM 的 RTX 5090 显卡上，该版本可实现约 447 tok/s 的结构化输出速度和 268 tok/s 的散文生成速度，并同时支持动态视觉、工具调用以及长达 1M 的上下文。此外，该版本还为 DeepSeek V4.1 Flash 1214 带来了更快的解码、共享专家和多卡预填充内核。

reddit · r/LocalLLaMA · jesdga95 · 12月18日 17:30

**「背景」** Basalt 是一个针对大语言模型推理优化的开源推理引擎，旨在通过定制量化和硬件加速在消费级和爱好者硬件上实现高吞吐量。

**「影响」** 拥有 RTX 50 系列等现代消费级 GPU 的开发者和用户现在可以在本地以极高的吞吐量和接近无损的质量运行 Mistral 5 Nano 模型。

**「社区讨论」** 社区用户对该版本的性能提升表现出极大的热情，部分用户分享了在双 RTX 5060 Ti 等硬件上的测试数据并探讨了量化方案的选择，也有用户反馈了在旧款或多卡配置下对更小量化规格的需求。

**标签**: `#Artificial Intelligence`, `#Machine Learning`, `#Open Source`, `#Hardware`, `#Software Engineering`

---

<a id="item-tech-news-11"></a>
### [华为目标 2027 年 AI 芯片出货超 200 万颗](https://www.reuters.com/world/china/huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal-2026-12-18/) ⭐️ 7.0/10

路透社于 12 月 18 日援引知情人士报道，华为已向供应商发出规划指引，目标在 2027 年出货 AI 芯片超过 200 万颗，约为今年的两倍。知情人士指出这仅为规划指引而非确定预测，且高带宽内存（HBM）短缺可能使该目标落空，华为已要求部分客户自备 HBM 或考虑改用较旧的内存规格。

telegram · zaihuapd · 12月18日 10:37

**「背景」** 华为此前曾由轮值董事长徐直军透露其升腾芯片在 200 万颗出货目标的前一年（即 2026 年）出货量已超过 100 万颗。HBM 作为高性能 AI 芯片不可或缺的高速内存，其全球供应链一直面临产能与供应的紧张局势。

**「影响」** 相关采购客户可能需要自行筹备高带宽内存，或接受部分产品降级使用 HBM2、HBM2E 以及 LPDDR5 等旧规格内存带来的性能折让。

**标签**: `#Artificial Intelligence`, `#Hardware`, `#Semiconductors`, `#Supply Chain`

---

<a id="item-tech-news-12"></a>
### [英伟达要求云客户核查下游并上报疑似出口管制违规](https://thenextweb.com/news/nvidia-neoclouds-export-controls-vet-downstream-customers-cnbc) ⭐️ 7.0/10

英伟达已要求其云服务客户核查直接客户之外的下游算力使用方，并在发现疑似出口管制违规时进行上报，同时应要求提供核查记录。这一要求出台于美国 11 月 19 日生效的限制中国企业远程访问先进 AI 芯片的规则之后。此前，黄仁勋曾于 12 月 3 日在参议院作证时表示，芯片商几乎不可能知道芯片在数层之后由谁使用。

telegram · zaihuapd · 12月18日 14:24

**「背景」** 美国针对先进 AI 芯片实施了一系列出口管制政策，并在近期出台了旨在限制中国企业远程访问这些芯片的新规则，从而对云服务商及其下游客户的合规审查提出了新的要求。

**「影响」** 租用英伟达芯片的云服务商和下游客户需要建立更严格的身份核查和审计流程，以满足合规要求并应对潜在的监管审查。

**标签**: `#Nvidia`, `#Artificial Intelligence`, `#Export Controls`, `#Cloud Computing`, `#Industry Policy`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储威廉姆斯称人工智能驱动的通货膨胀或需更高利率](https://www.cnbc.com/2026/12/18/fed-williams-ai-inflation-interest-rates.html) ⭐️ 9.0/10

纽约联邦储备银行行长约翰·威廉姆斯表示，人工智能相关投资带来的经济需求正在推高物价，未来几年可能需要采取更高的利率来平衡供需。

rss · CNBC Finance · 12月18日 19:54

**「背景信息」** 在此之前，联邦公开市场委员会在会议上将基准利率上调了四分之一个百分点，而白宫则认为供应冲击正在消退并主张降息。

**「市场影响」** 利率预期上升直接影响了金融市场对未来货币政策走向的判断，促使市场重新评估美联储下一次会议的动向。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Inflation`, `#Artificial Intelligence`, `#Monetary Policy`

---

<a id="item-finance-news-2"></a>
### [美联储考虑调整利率“点阵图”与沟通机制](https://www.cnbc.com/2026/12/18/fed-dot-plot-interest-rate-projections-2027.html) ⭐️ 8.0/10

美联储主席凯文·沃尔什（Kevin Warsh）及其他官员正重新评估利率“点阵图”及整体经济预测摘要的未来，并预计将在 2027 年对沟通方式进行重大调整。

rss · CNBC Finance · 12月18日 17:11

**「背景介绍」** 该“点阵图”由前美联储主席本·伯南克于 2012 年创立，旨在提升中央银行的透明度，展示各位官员对未来利率路径的个人预期。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Monetary Policy`, `#Financial Markets`, `#Economic Policy`

---

<a id="item-finance-news-3"></a>
### [英伟达向海外云服务商提出服务器分成新模式](https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers?srnd=phx-technology) ⭐️ 8.0/10

据彭博社知情人士报道，英伟达已开始向美国以外的云服务商提出新商业模式，要求保留搭载最新 Vera Rubin 200 芯片的数据中心服务器所有权，并与云服务商按租用图形处理器（GPU，一种专门用于处理大量复杂计算的微处理器）的每小时价格进行收入分成。

telegram · zaihuapd · 12月18日 05:00

**「背景」** 在此之前，半导体公司通常向云服务商直接出售硬件，而此次英伟达要求云服务商作出多年期承诺来试用其新芯片。

**「影响」** 这一模式改变了传统硬件销售方式，可能影响海外云服务商的资本支出结构和成本核算方式。

**标签**: `#NVIDIA`, `#Cloud Computing`, `#Semiconductors`, `#Business Model`

---

<a id="item-finance-news-4"></a>
### [美军士兵因利用机密信息在预测市场获利被判电汇欺诈罪](https://www.cnbc.com/2026/12/18/polymarket-maduro-raid-gannon-van-dyke-wire-fraud-verdict.html) ⭐️ 7.0/10

一名美国陆军特种部队士兵因使用涉美军突袭委内瑞拉行动的机密信息在预测市场平台 Polymarket 上交易并获利超过 40 万美元，于周五被曼哈顿联邦法院陪审团裁定一项电汇欺诈罪名成立。

rss · CNBC Finance · 12月18日 23:35

**「背景」** 预测市场是一种允许人们对未来事件结果进行买卖押注的平台，被告此前被指控利用非公开政府信息进行交易并面临多项指控。

**「影响」** 该裁决标志着首起针对预测市场平台内幕交易的刑事案件审结，向利用敏感政府信息谋取私利的人员发出了将承担刑事责任的警示。

**标签**: `#prediction markets`, `#wire fraud`, `#insider trading`, `#regulation`, `#Polymarket`

---