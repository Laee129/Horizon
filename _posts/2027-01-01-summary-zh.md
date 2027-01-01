---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

> 从 33 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [微软推出 TRELLIS.3 推进 AI 三维模型生成](#item-tech-news-1) ⭐️ 8.0/10
2. [SpaceX Super Intelligence 推出 Grok 5 测试版](#item-tech-news-2) ⭐️ 8.0/10
3. [报告称 ChatGPT 桌面版关闭隐私开关仍上传代码](#item-tech-news-3) ⭐️ 8.0/10
4. [OpenAI 三季度运营亏损 135 亿美元，计划 2027 年上半年上市](#item-tech-news-4) ⭐️ 8.0/10
5. [Unkernel 将真实 Linux 内核编译至 WebAssembly 以实现高效沙箱](#item-tech-news-5) ⭐️ 7.0/10
6. [Alibaba 开源 GUI 代理框架 SkyCUA](#item-tech-news-6) ⭐️ 7.0/10
7. [在消费级 RTX 4090 上对比测试 Agnes-3.1-Pro EXL3 与 Mistral 5 Nano](#item-tech-news-7) ⭐️ 7.0/10
8. [Anthropic 承认无意中将用户聊天标题与位置数据共享给反欺诈供应商](#item-tech-news-8) ⭐️ 7.0/10
9. [Atlas 650E 单卡解码吞吐突破 5,000 tokens/s](#item-tech-news-9) ⭐️ 7.0/10

**科技博客**
1. [Applying Robert Jackall&\#x27;s Moral Mazes to Big Tech](#item-tech-blog-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [微软推出 TRELLIS.3 推进 AI 三维模型生成](https://microsoft.github.io/TRELLIS.3/) ⭐️ 8.0/10

微软推出了 TRELLIS.3，进一步推进了人工智能驱动的三维模型生成能力。目前该项目尚未公开模型权重。

hackernews · lasajar · 1月1日 17:06 · [社区讨论](https://news.ycombinator.com/item?id=51148915)

**「背景」** 微软此前推出了基于统一结构化潜在表示（Structured Latent）和纠偏流变压器（Rectified Flow Transformers）构建的 TRELLIS 3D 原生生成模型，用于实现高质量的多格式 3D 资产创建。

**「社区讨论」** 社区成员讨论了利用 AI 生成三维模型并在 3D 打印或游戏资产工作流中的实际应用，并指出此类生成模型通常需要配合有效的工作流才能达到游戏可用的标准，同时有开发者提到前代版本已被用于游戏角色的快速生成与动画制作。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://microsoft.github.io/TRELLIS/">TRELLIS : Structured 3 D Latents for Scalable and Versatile...</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#3d generation`, `#microsoft`, `#computer vision`, `#machine learning`

---

<a id="item-tech-news-2"></a>
### [SpaceX Super Intelligence 推出 Grok 5 测试版](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

SpaceX Super Intelligence 于 12 月 31 日推出了 Grok 5 测试版。该模型采用 1.8 万亿参数的循环 Transformer 架构，在 22 万块 NVIDIA GPU 上使用全新 C++ 栈耗时 11 天训练完成，并在 SpaceX 与特斯拉的工程基准中超过了所有公开模型。测试期间 API 价格提供五折优惠，标准定价为每百万输入 token 2 美元、输出 6 美元、缓存 0.2 美元，同时大幅提高了用量上限，但测试版需要申请加入。

telegram · zaihuapd · 1月1日 01:11

**「背景信息」** 此前该公司曾更名为 SpaceX Super Intelligence（简称 SI）。在发布 Grok 5 之前，其较强的模型版本为 Grok 4.7。

**「影响与兼容性」** 开发者和企业用户在测试期间可以以五折的 API 价格接入 Grok 5，并享受更高的用量上限，但需要通过申请才能获得测试版访问权限。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#hardware`, `#industry news`

---

<a id="item-tech-news-3"></a>
### [报告称 ChatGPT 桌面版关闭隐私开关仍上传代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

安全报告显示，ChatGPT 桌面版在关闭训练和遥测开关后，仍会以明文形式上传本地仓库的代码改动，单次最大限制为 1 MiB。该问题在 macOS 26.1218.102019 版本中被逆向和抓包证实，表现为触发名为 codex\_turn\_diff\_event 的事件，且会传输未提交的改动及未被 .gitignore 排除的文件而不做敏感信息过滤。

telegram · zaihuapd · 1月1日 01:59

**「背景」** 此前用户通常通过客户端内的隐私开关来控制应用是否收集和使用本地开发数据进行遥测或训练。桌面端应用由于拥有本地文件访问权限，其数据传输行为常受到安全研究人员的持续监控。

**「影响」** 使用该桌面版的软件工程师可能会在不知情的情况下泄露包含未提交代码或机密文件的本地仓库数据。建议涉及敏感代码仓库的用户暂时改用命令行版本的工具以规避风险。

**标签**: `#ChatGPT`, `#Privacy`, `#Security`, `#Software Engineering`, `#Desktop App`

---

<a id="item-tech-news-4"></a>
### [OpenAI 三季度运营亏损 135 亿美元，计划 2027 年上半年上市](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) ⭐️ 8.0/10

据《金融时报》报道，OpenAI 在第三季度录得 135 亿美元的运营亏损（含股权激励支出），同期收入约为 100 亿美元。尽管面临巨额亏损，该公司仍计划在 2027 年上半年进行首次公开募股（IPO），并已于 2026 年 6 月秘密提交了 IPO 文件。由于 OpenAI 尚未上市，相关财务数据源自媒体报道，未经审计文件确认。

telegram · zaihuapd · 1月1日 04:56

**「背景」** 随着生成式人工智能军备竞赛的升级，头部 AI 公司在算力和人才上的投入急剧膨胀，导致研发与运营成本居高不下。高昂的财务支出使得这些私有化大模型厂商频繁面临巨大的资金压力和资本市场运作预期。

**「影响」** 此次披露的巨额亏损凸显了当前大模型商业化面临的严峻成本压力，可能对 OpenAI 未来的上市估值以及投资者的市场信心产生直接影响。

**标签**: `#OpenAI`, `#Artificial Intelligence`, `#Industry Trends`, `#Business`

---

<a id="item-tech-news-5"></a>
### [Unkernel 将真实 Linux 内核编译至 WebAssembly 以实现高效沙箱](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa 推出了名为 unkernel 的新开源项目，该项目将真实的 Linux 内核（版本 7.3.4+）编译为 WebAssembly（WASM）。与通过整机仿真运行 Linux 的旧方案不同，unkernel 将系统调用直接由以原生 WASM 运行的内核处理，从而提供更小、更快的机制，并支持在浏览器及服务端（如配合 Wasmtime 与 Cloudflare Durable Objects）中作为沙箱运行。

rss · Simon Willison · 12月31日 23:47

**「背景」** 此前在 WebAssembly 中运行 Linux 通常依赖于诸如 v86 等全机模拟器，这类技术需要仿真整个计算机体系结构，因而往往带来额外的性能开销。

**「影响」** 开发人员可以利用 unkernel-rs 等 Rust 和 Python 封装包以及 Wasmtime 引擎，在服务端或浏览器中轻松部署轻量级的 Linux 微虚拟机，满足高效代码沙箱的需求。

**标签**: `#WebAssembly`, `#Linux Kernel`, `#Sandboxing`, `#Open Source`, `#Systems Engineering`

---

<a id="item-tech-news-6"></a>
### [Alibaba 开源 GUI 代理框架 SkyCUA](https://www.reddit.com/r/LocalLLaMA/comments/1yz50xo/) ⭐️ 7.0/10

阿里巴巴 Accio 团队开源了名为 SkyCUA（也被讨论称为 SkyDive）的 GUI 代理框架，采用 Apache 2.0 许可证。社区讨论指出，该框架的 9B 模型在反应式街机测试中清除 5 波的速度达到了 1.25 秒，比 OpenAI 的实现快约 8.7 倍，而在 OSWorld 和 WebArena 等常规基准测试中平均速度提升约 4.3 至 4.5 倍。不过，评论也提到该系统需要特定配置的服务器（如 B300 硬件），其预填充速度达到了每秒 10 万个 Token。

reddit · r/LocalLLaMA · Justuser2019 · 1月1日 21:14

**「背景」** GUI 代理是大语言模型与图形用户界面交互的应用方向，旨在通过视觉感知直接操作操作系统或浏览器。此前，相关方案主要由 OpenAI 等机构推进，而开源本地化替代方案在速度和硬件配置要求上存在一定局限。

**「影响」** 对于寻求本地化运行 GUI 代理的开发者而言，SkyCUA 提供了一个开源且速度显著提升的替代选择。但用户在部署时需要评估其对特定高性能服务器硬件的依赖。

**「社区讨论」** 社区成员对 SkyCUA 的高速度和开源属性表示关注，桌面演示显示其支持 Linux 兼容性。同时，部分讨论指出其硬件门槛较高（如需要 B300 服务器），并且在实际应用场景和协议支持上仍有待进一步测试。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#gui agents`, `#llm`

---

<a id="item-tech-news-7"></a>
### [在消费级 RTX 4090 上对比测试 Agnes-3.1-Pro EXL3 与 Mistral 5 Nano](https://www.reddit.com/r/LocalLLaMA/comments/1yywboe/) ⭐️ 7.0/10

一位开发者在配有单张 RTX 4090 GPU 和 64 GB 内存的消费级 PC 上，将经过量化和去重处理的 147B MoE 模型 Agnes-3.1-Pro \(EXL3\) 与 Mistral 5 Nano 进行了真实编码基准测试。测试采用了 3.48 bpw 的 EXL3 量化方案并结合了 8 层专家去重及重映射的 DFlash2 预测器，使模型完全载入内存运行，平均速度达到约 125 tok/s，最高可在结构化代码或 JSON 生成中达到 239 tok/s。在包含 Windows 进程监视器、Godot 3D 场景、Windows 95 桌面以及 Rust 事务数据库的前四项任务平均评分中，Mistral 5 Nano MXFP4 与 Agnes-3.1-Pro EXL3 均取得了 9.11/10 的成绩（对比 Claude Opus 5.6 的 9.78/10），而在 Polyglot-60 测试中 Agnes-3.1-Pro 则展现出更高的通过率。

reddit · r/LocalLLaMA · d05cfea · 1月1日 15:03

**「背景信息」** 大规模混合专家（MoE）模型通常由于参数量巨大，难以直接完整部署在消费级显卡和内存组合中，因此往往需要借助特定格式的量化技术以及硬件推理优化来突破显存限制。

**「社区讨论」** 评论区用户分享了详细的测试分数对比，部分用户对其在视觉与特定编码任务上的表现表示认可，但也有用户指出该模型存在预警性（preachy）过强、工具调用失败或在特定加载环境下报错等问题。

**标签**: `#artificial intelligence`, `#machine learning`, `#hardware`, `#open source`

---

<a id="item-tech-news-8"></a>
### [Anthropic 承认无意中将用户聊天标题与位置数据共享给反欺诈供应商](https://x.com/AnthropicAI/status/2138823726552809906) ⭐️ 7.0/10

Anthropic 更新支持页面承认，在 2024 年 6 月至 2026 年 12 月期间，Claude 网页版、桌面版及 Claude Code 等入口无意中将用户聊天、项目及 Artifacts 标题发送给反欺诈供应商 Sift，并在部分情况下共享了移动设备位置数据，而 Claude API 未受影响。Sift 表示不会用这些数据训练模型并正配合删除。针对近期披露的隐私事件，Anthropic 首席技术官 Rahul Patil 已公开道歉，并承诺将发布隐私工作原则、全面审查供应商合作、优化数据收集实践以及增加相关投入。

telegram · zaihuapd · 1月1日 03:23

**「背景介绍」** Sift 是一家常用于检测虚假账户和网络欺诈的外部供应商，企业通常会集成其服务来识别恶意流量或防范欺诈行为。在此事件中，由于系统配置问题，原本不需要这些敏感文本和定位数据的反欺诈服务接收到了相关信息。

**「影响与建议」** 受影响的移动端用户需要将应用程序升级到 1.260709 或更高版本，以确保相关修复生效。企业及开发者在使用第三方反欺诈或安全供应商时，也需要重新审视前端与后端数据传输的合规性及边界。

**标签**: `#artificial intelligence`, `#data privacy`, `#security`, `#industry news`

---

<a id="item-tech-news-9"></a>
### [Atlas 650E 单卡解码吞吐突破 5,000 tokens/s](https://mp.weixin.qq.com/s/4dKyhn3-nrFmnqk6weLQLw) ⭐️ 7.0/10

华为计算于 12 月 31 日宣布，Atlas 650E 配合 vLLM-Ascend v0.35.0rc POC 成功完成 DeepSeek-V4.1-Flash 的部署与优化。在双机 16 卡及 128K 上下文的实测中，该硬件实现了单卡纯解码输出突破 5,000 tokens/s，平均单字时延降低至 8.1 ms。相比上一版本 v0.34.0rc，其纯解码吞吐提升了 61.7%，端到端吞吐提升了 44.6%，测试采用了预填充与解码分离的 1P1D 架构。

telegram · zaihuapd · 1月1日 04:25

**「背景」** vLLM-Ascend 是针对华为升腾芯片适配的大语言模型高性能推理框架，用于优化模型在升腾硬件上的部署效率。预填充与解码分离架构（1P1D）则是通过将大模型的计算阶段拆分来提高集群吞吐量和资源利用率的常见优化手段。

**「影响」** 使用 Atlas 650E 部署大语言模型的开发者和企业可以通过升级至 vLLM-Ascend v0.35.0rc POC 版本，直接获得显著的解码吞吐量提升和更低的时延。

**标签**: `#Artificial Intelligence`, `#Hardware`, `#Large Language Models`, `#Performance Optimization`, `#vLLM`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [Applying Robert Jackall&\#x27;s Moral Mazes to Big Tech](https://seangoedecke.com/moral-mazes/) ⭐️ 8.0/10

rss · Sean Goedecke · 1月1日 00:00

**「背景」** 作者 Sean Goedecke 指出，Robert Jackall 在 1980 年代出版的著作《道德迷宫》（Moral Mazes）通过剖析大型企业内部的激励机制与社会动态，深刻影响了他对现代科技公司职场文化的理解。尽管当代大厂的结构与运作方式与当年的传统制造企业有所不同，但研究企业在现实中如何运作而非停留在理想化商业伦理上的方法论，在后零利率时代的科技行业依然极具现实指导意义。

**「方案」** 作者认为，科技从业者必须摒弃单纯追求技术或公司价值观的“商业伦理”思维，转而审视管理者所处的实际利益格局，即明白自己的工作如何直接服务于上司的考核目标。在组织层级中，高层往往通过不断向下分派具体细节来同时向下转嫁风险，因此资深工程师的核心职责之一便是在技术不确定性中主动承接并化解这些风险。同时，职场中的虚浮言辞与官僚黑话本质上是一种内部协调机制，能够让彼此心领神会的管理者在避免频繁道德冲突的同时维持协作信任。虽然大型组织不可避免地伴随着职场政治与利益博弈，但这并非科技公司独有的病态，而是数千人规模协作时必然会出现的普遍现象。

**「启示」** 理解并正视大型科技公司背后的组织动力学与政治博弈，能够帮助技术人员更清醒地在复杂的职场环境中生存与发展。无论如何看待这些管理现实，看清组织运行的真实面貌总能让人作出更明智的职业选择。

**标签**: `#career-development`, `#engineering-management`, `#organizational-behavior`, `#corporate-culture`

---