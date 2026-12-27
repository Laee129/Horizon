---
layout: default
title: "Horizon Summary: 2026-12-27 (ZH)"
date: 2026-12-27
lang: zh
---

> 从 43 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [OpenAI 称其内部 AI 已证明 BSD 猜想更强形式](#item-tech-news-1) ⭐️ 9.0/10
2. [JSON Huang：在 GPU 上高效解析 JSON 的算法](#item-tech-news-2) ⭐️ 8.0/10
3. [Asahi Linux 发布 Apple Silicon 硬件支持与逆向进展报告](#item-tech-news-3) ⭐️ 8.0/10
4. [SK 海力士提前量产 HBM4E 内存，八层 32 GB 版本先行](#item-tech-news-4) ⭐️ 8.0/10
5. [针对简化轮数 SHA-512 的新型碰撞攻击研究](#item-tech-news-5) ⭐️ 7.0/10
6. [英伟达 AI 芯片占全球 EUV 光刻产能份额升至 6%-9%](#item-tech-news-6) ⭐️ 7.0/10
7. [Dav1d 1.6.0 “Concorde” 发布，带来并发与性能优化](#item-tech-news-7) ⭐️ 7.0/10
8. [华硕服务器主板取消板载 PCIe 插槽，改用铜缆布线支持 192 条 PCIe 6.0 通道](#item-tech-news-8) ⭐️ 7.0/10
9. [Antigravity 开放云端部署功能，支持所有用户直接发布应用](#item-tech-news-9) ⭐️ 7.0/10

**财经新闻**
1. [中国前 11 月工业企业利润增长 14.8%](#item-finance-news-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenAI 称其内部 AI 已证明 BSD 猜想更强形式](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 9.0/10

OpenAI 宣布其内部人工智能已成功证明伯奇和斯温纳顿-戴尔猜想（BSD 猜想）的更强形式，并在 GitHub 上发布了相关结果。此前该模型在 12 月 19 日刚刚提出较弱形式的证明，六天后便实现了这一进展。该模型在证明过程中提出了两个新数学理论，其中一个理论的配套长文达 4 篇之多。不过，这些证明目前仍处于等待独立同行评审和验证的阶段。

telegram · zaihuapd · 12月27日 13:53

**「背景」** 伯奇和斯温纳顿-戴尔猜想（BSD 猜想）是数学界著名的七大千禧年大奖难题之一，长期以来一直吸引着全球数学家进行研究。AI 在高等数学和复杂定理证明领域的应用近期正受到高度关注。

**「影响」** 伦敦数学教授 Abhishek Saha 指出，该模型在证明中展现出的能力显示出类似递归自我改进的迹象，这可能对未来 AI 辅助科学发现产生深远影响。然而，在学术界完成独立审查和验证之前，其实际科学价值仍有待确认。

**标签**: `#Artificial Intelligence`, `#Mathematics`, `#OpenAI`, `#Research`, `#Millennium Prize Problems`

---

<a id="item-tech-news-2"></a>
### [JSON Huang：在 GPU 上高效解析 JSON 的算法](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 8.0/10

作者 matthewmatthew 推出了名为 JSON Huang 的 GPU JSON 解析算法，并公开了配套的 pleasant 库以分享底层解析机制。该项目旨在通过 GPU 的并行计算能力，在原始吞吐量和能效上超越现有的 CPU 端 SIMD 解析器（如 simdjson）。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** 长期以来，JSON 解析主要依赖基于 CPU 的向量化指令（SIMD）来加速文本处理。由于 JSON 格式固有的串行依赖和复杂的语法状态，将其高效映射到具有高度并行特性的 GPU 架构上一直是一项技术挑战。

**「影响」** 对于需要处理大规模非结构化数据的分析引擎和数据库，该算法为直接在 GPU 上进行数据暂存和解析提供了新的技术路径，有助于减少 CPU 与 GPU 之间的数据搬运开销。

**「社区讨论」** 社区评论认为该项目对并行计算中的前缀和（prefix sum）及状态机单子（monads）的应用做出了很好的解释。不过，有评论指出对于小文件而言，GPU 解析的传输和调度开销可能会抵消其性能优势。

**标签**: `#GPUs`, `#JSON`, `#Algorithms`, `#Performance Engineering`, `#Hardware`

---

<a id="item-tech-news-3"></a>
### [Asahi Linux 发布 Apple Silicon 硬件支持与逆向进展报告](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 项目发布了最新进展报告，详细介绍了针对 Apple Silicon 硬件的复杂逆向工程工作与支持更新。报告深入剖析了触控板机械原理以及音频采样率处理等底层技术细节。该项目持续通过详尽的技术文档向社区同步开源进展。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景介绍」** Asahi Linux 是一个致力于将 Linux 操作系统移植到搭载 Apple Silicon 芯片的 Mac 计算机上的开源项目。由于苹果硬件的专有特性，该项目需要对底层硬件进行大量的逆向工程才能实现完全的驱动支持。

**「社区讨论」** 社区评论高度赞赏了该项目发布的详尽技术报告，认为其透明的沟通与深入的底层逆向解析极具价值。部分用户表示在等待特定功能（如 Touch ID 支持）完善后再进行日常安装。

**标签**: `#Linux`, `#Apple Silicon`, `#Open Source`, `#Hardware Reverse Engineering`, `#Operating Systems`

---

<a id="item-tech-news-4"></a>
### [SK 海力士提前量产 HBM4E 内存，八层 32 GB 版本先行](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 8.0/10

SK 海力士于 12 月 27 日宣布完成下一代 AI 用 DRAM“HBM4E”的开发，并比原计划提前启动量产，首先投产由 8 颗 32 Gb DRAM 裸片垂直堆叠的八层 32 GB 版本。该产品采用第六代 10 纳米级工艺 DRAM、12 纳米基底芯片和 Advanced MR-MUF 封装，每引脚速度超 16 Gbps，能效较上一代 HBM4 提升逾 20%。此外，该公司此前已于 6 月开始提供 12 层 48 GB 版本的送样。

telegram · zaihuapd · 12月27日 06:06

**「背景」** 随着人工智能和高性能计算对数据带宽与能效的要求不断提升，高带宽内存（HBM）技术持续快速迭代，各大内存制造商在先进制程和封装技术上的竞争也日益激烈。

**「影响」** 这一提前量产的举措为人工智能硬件厂商提供了更高传输速度和更低能效比的内存选项，有助于进一步缓解高性能计算场景下的带宽瓶颈。

**标签**: `#Hardware`, `#Artificial Intelligence`, `#Memory`, `#Semiconductors`

---

<a id="item-tech-news-5"></a>
### [针对简化轮数 SHA-512 的新型碰撞攻击研究](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

一则新研究论文详细介绍了针对简化轮数 SHA-512 的实用碰撞攻击，将 38 步变体的复杂度阈值显著降低。虽然完整的 80 步 SHA-512 依然保持安全且未被破解，但该方法也同样适用于 38 到 39 步的 SHA-256。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是一种密码学散列函数，标准完整版本包含 80 个处理步骤（或轮数）。密码学研究通常通过分析减少轮数的简化版本来评估算法的安全性边界。

**「影响」** 安全性研究人员和开发人员需要关注这一复杂度下降趋势，但目前生产环境中使用完整 80 步的 SHA-512 应用程序暂不需要更换加密算法。

**「社区讨论」** 评论指出，虽然 38 步碰撞的计算成本在过去一年中大幅下降且进展显著，但完整的 80 步 SHA-512 远未被攻破，因此这并非针对完整算法的直接威胁。

**标签**: `#Cryptography`, `#SHA-512`, `#Security`, `#Research`

---

<a id="item-tech-news-6"></a>
### [英伟达 AI 芯片占全球 EUV 光刻产能份额升至 6%-9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

一项分析显示，英伟达占全球极紫外（EUV）光刻机产能的份额已从 2023 年的 1%大幅跃升至 6%-9%。这一增长凸显了人工智能硬件生产在供应链中的规模扩张，以及先进制程晶圆制造产能的集中趋势。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景介绍」** 极紫外（EUV）光刻技术是制造高精度、先进制程处理器和 AI 芯片的核心工艺，目前全球产能主要集中在极少数供应商手中。

**「社区讨论」** 社区讨论主要集中在 EUV 产能的其余流向、极少数厂商垄断制造设备的供应链脆弱性，以及未来计算瓶颈可能从芯片制造转向能源和散热等方面。

**标签**: `#Artificial Intelligence`, `#Hardware`, `#Semiconductors`, `#Supply Chain`

---

<a id="item-tech-news-7"></a>
### [Dav1d 1.6.0 “Concorde” 发布，带来并发与性能优化](https://jbkempf.com/blog/2026/dav1d-1.6.0/) ⭐️ 7.0/10

开源 AV1 视频解码器 Dav1d 发布了 1.6.0 版本，代号“Concorde”。新版本针对底层并发机制进行了优化，解决了此前线程频繁唤醒却无事可做的问题，从而提升了多线程解码的性能表现。

hackernews · ksec · 12月27日 06:48 · [社区讨论](https://news.ycombinator.com/item?id=51071146)

**「背景」** dav1d 是由 VideoLAN 社区维护的开源、便携且注重性能的 AV1 视频解码器，广泛应用于多媒体软件与流媒体处理中。

**「社区讨论」** 评论者指出，Dav1d 1.6.0 解决了解码线程频繁唤醒却无任务可做的冗余开销，这一现象类似于 PostgreSQL 中早期 LISTEN/NOTIFY 机制所面临的上下文切换问题。另有讨论提及对未来 AV2 支持的关注，以及希望进一步通过汇编实现来极致提升性能的愿望。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://jbkempf.com/blog/2026/dav1d-1.6.0/">dav 1 d 1 . 6 . 0 Concorde | Jean-Baptiste Kempf</a></li>

</ul>
</details>

**标签**: `#av1`, `#video-codec`, `#open-source`, `#performance`, `#software-engineering`

---

<a id="item-tech-news-8"></a>
### [华硕服务器主板取消板载 PCIe 插槽，改用铜缆布线支持 192 条 PCIe 6.0 通道](https://www.reddit.com/r/LocalLLaMA/comments/1yuystp/) ⭐️ 7.0/10

华硕新款服务器主板为即将推出的 AMD EPYC 处理器设计，彻底取消了传统的板载 PCIe 插槽，转而利用 MCIO 和 MXIO 铜缆来布线多达 192 条 PCIe 6.0 通道。其中 128 条通道被引至机箱前端，为 32 个 E3.S 固态硬盘提供无 PCIe 交换机的独立 PCIe 6.0 x4 接口，其余通道则服务于常规 PCIe 插槽、OCP NIC 3.0 插槽以及 M.2 引导盘。

reddit · r/LocalLLaMA · UnitedRevenue1882 · 12月27日 18:09

**「背景」** 随着 PCIe 6.0 引入 PAM4 调制技术并在 64GT/s 速率下运行，长距离 PCB 走线会产生严重的插入损耗和信号完整性问题。服务器制造商正转向采用铜缆（如 MCIO）将高速信号直接路由至存储托架或扩展模块，以规避信号衰减。

**「影响」** 采用铜缆直接布线替代板载插槽能够保障超高速下的信号完整性，但也带来了机箱内部线缆管理复杂化以及定制转接线材需求增加的问题。

**「社区讨论」** 评论者指出，由于 PCIe 6.0 的高信号损耗，改用电缆直连前置 E3.S 硬盘托架在技术上合情合理，但这也引发了对多 GPU 机箱中线缆布线复杂度和转接线获取难度的讨论。

**标签**: `#Hardware`, `#Computer Systems`, `#PCIe 6.0`, `#Servers`, `#AMD`

---

<a id="item-tech-news-9"></a>
### [Antigravity 开放云端部署功能，支持所有用户直接发布应用](https://x.com/_mohansolo/status/2136898716070227969) ⭐️ 7.0/10

Google DeepMind 宣布向所有 Antigravity 用户开放云端部署功能，允许用户直接通过 Google Cloud 远程代理发布应用，而无需在本地配置云端工具。符合条件的 Google AI Pro 或 Ultra 个人账号在无需绑定信用卡的情况下，最多可免费部署 10 个线上应用。用户在对话中描述应用需求后，系统将自动完成 Cloud Run、Firestore 及 Google 登录的配置，并生成可分享的 HTTPS 链接。

telegram · zaihuapd · 12月27日 03:00

**「背景」** 过去开发者在云端部署由 AI 工具生成或辅助编写的应用时，往往需要在本地手动配置复杂的云工具链和环境。Cloud Run 和 Firestore 是 Google Cloud 提供的无服务器运行环境和数据库服务，常用于托管现代 Web 应用与后端服务。

**「影响」** 符合条件的个人开发者能够以更低的门槛和零本地配置成本，将对话中生成的应用快速上线并分享给他人测试。

**标签**: `#Google Cloud`, `#DeepMind`, `#Cloud Deployment`, `#Developer Tools`, `#AI Agents`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [中国前 11 月工业企业利润增长 14.8%](https://www.peopleapp.com/column/30053859878-500007847075) ⭐️ 8.0/10

国家统计局 12 月 27 日公布的数据显示，2026 年前 11 个月中国规模以上工业企业利润同比增长 14.8%，利润总额达 7.45 万亿元人民币；其中，电子设备制造商利润同比激增 103.1%。

telegram · zaihuapd · 12月27日 04:27

**「背景」** 国家统计局表示，工业企业利润增长主要由人工智能相关设备的持续需求带动。

**「影响」** 电子设备制造业的强劲增长反映了人工智能硬件需求的扩大，直接推动了相关高技术产业的经济效益。

**标签**: `#China Economy`, `#Industrial Profits`, `#Electronic Equipment`, `#Artificial Intelligence`, `#Macroeconomic Data`

---