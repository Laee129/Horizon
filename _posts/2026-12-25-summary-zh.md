---
layout: default
title: "Horizon Summary: 2026-12-25 (ZH)"
date: 2026-12-25
lang: zh
---

> 从 41 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [Debian anacron 软件包中发现后门漏洞](#item-tech-news-1) ⭐️ 9.0/10
2. [苏黎世联邦理工学院发现 60 余篇 ICLR 2027 论文存在数据造假](#item-tech-news-2) ⭐️ 9.0/10
3. [vLLM v0.36.0 发布：带来广泛模型支持与高级性能优化](#item-tech-news-3) ⭐️ 8.0/10
4. [Ruby 4.1.0 发布](#item-tech-news-4) ⭐️ 8.0/10
5. [ZeroTier 系统遭未授权访问，建议用户重建网络](#item-tech-news-5) ⭐️ 8.0/10
6. [Freenet 1.0 发布：采用 Rust 重写并集成 WebAssembly](#item-tech-news-6) ⭐️ 7.0/10
7. [《Grug 脑程序员》：警惕软件工程中的不必要复杂性](#item-tech-news-7) ⭐️ 7.0/10
8. [InclusionAI 发布 Ling-3.3-flash 混合专家多模态模型](#item-tech-news-8) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Debian anacron 软件包中发现后门漏洞](https://lwn.net/Articles/1116500/) ⭐️ 9.0/10

安全研究员 Charlie Schaezlein 和谷歌安全团队发现，Debian 的 anacron 软件包版本 2.3-46 至 2.3-53 中藏有后门，攻击者可借此以 root 权限运行代码。该后门于 2025 年 12 月以错误修复的名义被植入，载荷大小为 4 KB。截至目前，Ubuntu 已发布更新软件包，而 Debian 尚未发布安全公告（DSA）或修复版本。

rss · LWN.net · 12月25日 17:18

**「背景」** Anacron 是一款用于类 Unix 系统中执行定期任务的工具，通常在系统启动时或错过计划时间时以高权限运行，类似于传统的 cron 守护进程。

**「影响」** 使用受影响版本 anacron 的 Debian 系统面临高权限安全威胁，管理员应密切关注 Debian 安全公告并及时更新软件包。

**标签**: `#security`, `#debian`, `#linux`, `#vulnerability`, `#open source`

---

<a id="item-tech-news-2"></a>
### [苏黎世联邦理工学院发现 60 余篇 ICLR 2027 论文存在数据造假](https://www.reddit.com/r/MachineLearning/comments/1yt99vr/) ⭐️ 9.0/10

苏黎世联邦理工学院的研究人员发现，在 ICLR 2027 的 65 篇投稿中存在严重的数值异常，其中包括 12 篇已被接受的论文。在其中的 35 篇论文里，作者将随机生成的数字伪装成图表结果。研究人员指出，此类现象自 2026 年起显著增多，可能与大语言模型在论文撰写过程中的广泛使用有关。

reddit · r/MachineLearning · Strong\_Boy\_757 · 12月25日 11:50

**「背景」** ICLR（国际学习表征会议）是机器学习和人工智能领域的顶级学术会议之一，论文同行评审过程对学术诚信有着极高的要求。随着大语言模型在学术写作中的普及，学术界和评审人员面临着识别自动化生成内容与虚假数据的巨大挑战。

**「社区讨论」** 社区讨论对学术不端行为表现出强烈愤慨，有评论者呼吁对涉事作者实施行业禁入，并建议顶级学术会议未来设立专门的红队来对抗此类违规行为。同时，也有观点担忧近年来可能存在大量由大语言模型产生的平庸或虚假学术论文。

**标签**: `#artificial intelligence`, `#machine learning`, `#academic integrity`, `#research ethics`, `#ICLR`

---

<a id="item-tech-news-3"></a>
### [vLLM v0.36.0 发布：带来广泛模型支持与高级性能优化](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 8.0/10

vLLM 项目发布了 v0.36.0 版本，包含来自 427 位贡献者的 1,055 次提交。该版本引入了对 Qwen4 MoE、Molmo3 多模态模型以及 Amazon-FMR Ergo 等大量新模型与多模态架构的支持。同时，新版本在注意力机制、KV 缓存及硬件加速方面带来了重大性能优化，包括 Hopper SM90 上的 FlashAttention 4 原生 FP8-KV 注意力、NVFP4 KV 缓存，以及针对 NVIDIA、AMD ROCm 和 Intel XPU 平台的广泛硬件适配与推理加速。

github · khluu · 12月25日 10:21

**「背景与前置概念」** vLLM 是一个开源的高吞吐量、低延迟的大语言模型推理和服务引擎，其核心通过 PagedAttention 等技术优化显存管理。随着新型混合专家模型（MoE）、多模态架构以及更低精度量化格式（如 FP8 和 NVFP4）的普及，持续跟进硬件底层的注意力机制与显存调度优化成为提升大模型推理性能的关键。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#software engineering`, `#computer systems`

---

<a id="item-tech-news-4"></a>
### [Ruby 4.1.0 发布](https://lwn.net/Articles/1116502/) ⭐️ 8.0/10

Ruby 4.1.0 已于 2026 年 12 月 25 日正式发布。此版本带来了多项重大技术更新，包括降低内存占用、支持后量子密码学（PQC）、改进并行执行，以及提升 ZJIT 即时编译器的性能。

rss · LWN.net · 12月25日 17:25

**「背景」** 作为传统，Ruby 项目会在每年圣诞节发布新版本。ZJIT 作为 Ruby 4.0 引入的下一代即时编译器（接替 YJIT），在此前的版本中首次亮相。

**「影响」** 使用 Ruby 4.1.0 的开发者和组织将受益于更低的内存消耗、增强的密码学安全性以及 ZJIT 带来的性能提升。

**标签**: `#Ruby`, `#Programming Languages`, `#Software Engineering`, `#JIT`, `#Cryptography`

---

<a id="item-tech-news-5"></a>
### [ZeroTier 系统遭未授权访问，建议用户重建网络](https://status.zerotier.com/posts/details/PEAUZTB) ⭐️ 8.0/10

虚拟网络服务商 ZeroTier 宣布其系统在 2026 年 12 月 18 日至 22 日期间遭遇未授权访问，并在 12 月 21 日发现了此次入侵。此次事件涉及内部网络、数据库、有限的账单数据以及可能受影响的代码仓库。由于攻击者可能接触到托管的控制器密钥，ZeroTier 建议用户重建网络、迁移设备、重置多因素认证并留意账户异常。

telegram · zaihuapd · 12月25日 04:13

**「背景介绍」** ZeroTier 是一种常用于构建虚拟局域网和实现跨网络设备互联的软件技术，其控制器负责管理网络配置和访问权限。控制器密钥若遭泄露，理论上可能使攻击者获得对相关虚拟网络配置的控制权限。

**「影响与建议」** 受此事件影响的用户需要尽快排查账户异常，并按照官方建议新建网络、迁移设备以及重置安全凭据，以防范潜在的配置篡改风险。

**标签**: `#security`, `#networking`, `#zerotier`, `#vulnerability`

---

<a id="item-tech-news-6"></a>
### [Freenet 1.0 发布：采用 Rust 重写并集成 WebAssembly](https://freenet.org/about/news/freenet-1-0/) ⭐️ 7.0/10

Freenet 1.0 已正式发布。该版本由 Ian Clarke 创建，使用 Rust 语言进行了完全重写并集成了 WebAssembly。该项目此前曾被称为 Locutus，而原先的 Freenet 项目已于 2023 年更名为 Hyphanet。

hackernews · theanonymousone · 12月25日 18:01 · [社区讨论](https://news.ycombinator.com/item?id=51052051)

**「背景」** 该项目最初被称为 Locutus，自 2019 年至 2023 年开发，随后更名为 Freenet。而早期由 Ian Clarke 创建的同名 Java 旧项目已于数年前更名为 Hyphanet。

**「社区讨论」** 评论者指出当前的 Freenet 与 2000 年代初期的同名项目并非同一个软件（后者已更名为 Hyphanet），并讨论了 WebAssembly 平台缺乏统一 ABI 的问题，以及该网络在提供强匿名性与自由言论方面的实际效用。

<details><summary>参考链接</summary>
<ul>
<li>Frequently Asked Questions - Freenet</li>
<li>Freenet - OpenHaven</li>

</ul>
</details>

**标签**: `#december-2023`, `#networking`, `#rust`, `#webassembly`, `#open-source`

---

<a id="item-tech-news-7"></a>
### [《Grug 脑程序员》：警惕软件工程中的不必要复杂性](https://grugbrain.dev/) ⭐️ 7.0/10

《Grug 脑程序员》（The Grug Brained Developer）是一篇以搞笑和讽刺风格探讨软件工程哲学的知名文章。该文主张拥抱简单性，并严厉警告开发者防范不必要的复杂性所带来的危害。

hackernews · tosh · 12月25日 13:35 · [社区讨论](https://news.ycombinator.com/item?id=51049398)

**「背景」** 软件工程领域长期面临过度设计和技术栈膨胀的问题，催生了各种倡导实用主义和代码可维护性的反思文化。

**「社区讨论」** 评论者普遍赞同该文关于“复杂性极度有害”的核心观点，认为它对指导初级程序员编写易于维护的代码具有重要价值；不过也有讨论指出，代码库变得混乱有时也源于缺乏抽象和架构，而非单纯的过度设计。

**标签**: `#software engineering`, `#developer culture`, `#code quality`, `#simplicity`

---

<a id="item-tech-news-8"></a>
### [InclusionAI 发布 Ling-3.3-flash 混合专家多模态模型](https://www.reddit.com/r/LocalLLaMA/comments/1yt9ppy/) ⭐️ 7.0/10

InclusionAI 推出了 Ling-3.3-flash，这是一个拥有 5600 亿总参数和每 token 激活 250 亿参数的混合专家（MoE）原生多模态模型，支持文本、图像和视频输入及 100 万 token 的上下文窗口。与前代 Ling-3.2-flash 相比，其在 Artificial Analysis Intelligence Index v5.1.1 上的得分从 30 提升至 41，在 Terminal-Bench-Science 0.1 和 HLE Diamond 上的分数分别从 19.1% 和 18.5 升至 39.0% 和 37.1。此外，该模型在 AA-Omniscience 基准测试中的幻觉率从 34.7% 降至 20.8%。

reddit · r/LocalLLaMA · Skyline34rGt · 12月25日 12:17

**「背景信息」** InclusionAI 先前曾推出过 Ling-3.2-flash 模型，新版本在相同参数规模下针对多模态理解、科学推理和事实可靠性进行了架构与性能升级。

**「影响与兼容性」** 由于该模型总参数量达到 5600 亿，普通本地硬件难以直接运行，硬件内存较小的用户可能需要等待更小的衍生版本或依赖量化方案。

**「社区讨论」** Reddit 社区用户对该模型的发布反应不一，部分用户期待其带来的性能提升，但也有不少用户指出其庞大的参数规模对本地消费级硬件构成了运行压力。

**标签**: `#Artificial Intelligence`, `#Machine Learning`, `#Multimodal Models`, `#Mixture of Experts`, `#Large Language Models`

---