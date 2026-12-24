---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

> 从 47 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [Anacron 软件包上游被植入后门](#item-tech-news-1) ⭐️ 9.0/10
2. [英伟达宣布转型为前沿人工智能模型公司并探索订阅制硬件](#item-tech-news-2) ⭐️ 8.0/10
3. [Rust 1.101.0 发布，带来逐函数优化注解与 SyncView 类型](#item-tech-news-3) ⭐️ 8.0/10
4. [Neutrino-2：260 亿参数推理模型压缩至 4.8GB](#item-tech-news-4) ⭐️ 8.0/10
5. [Fireworks AI 评测：DeepSeek V4.1 Flash 编程得分比肩 GPT-6.3 Astra 且成本更低](#item-tech-news-5) ⭐️ 8.0/10
6. [Jeff Geerling 成功在 ARM 平台上构建搭载 AMD RDNA3 GPU 驱动的黑苹果](#item-tech-news-6) ⭐️ 7.0/10
7. [LWN.net 周刊发布 2026 年 12 月 24 日刊](#item-tech-news-7) ⭐️ 7.0/10
8. [腾讯混元发布开源模型 Hy4.1 flash](#item-tech-news-8) ⭐️ 7.0/10
9. [OpenAI 为 ChatGPT 和 Codex 推出声音生成功能，Go 及以上付费用户可用](#item-tech-news-9) ⭐️ 7.0/10

**财经新闻**
1. [美国宣布中美贸易休战协议延长六个月](#item-finance-news-1) ⭐️ 8.0/10
2. [央视曝光社保挂靠代缴黑灰链条](#item-finance-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anacron 软件包上游被植入后门](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 9.0/10

anacron 软件包的上游版本被发现包含恶意后门，受影响版本为 2.3-46 至 2.3-53。Ubuntu 26.10 和 Kali Linux 等发行版已搭载了受影响的软件包。此事件凸显了核心系统组件面临的供应链安全风险。

hackernews · amlweems · 12月24日 19:48 · [社区讨论](https://news.ycombinator.com/item?id=51041924)

**「背景」** anacron 是一款用于在系统未持续开机时执行延迟周期性任务的 Linux 经典守护进程，通常作为核心工具集成在多个主流 Linux 发行版中。

**「影响」** 使用受影响版本（2.3-46 至 2.3-53）的 Linux 系统面临未经授权的执行风险，相关用户和发行版维护者需要尽快检查并更新软件包。

**「社区讨论」** 评论指出 Debian 稳定版未受此漏洞影响，因为其版本停留在较早的 2.3-43；但 Ubuntu 26.10、Kali Linux 以及 Debian 测试版均受到了波及。此外，社区成员对一个成熟且稳定的老旧软件包如何被合入如此巨大的无价值改动表示了担忧。

**标签**: `#security`, `#linux`, `#supply chain`, `#open source`, `#vulnerability`

---

<a id="item-tech-news-2"></a>
### [英伟达宣布转型为前沿人工智能模型公司并探索订阅制硬件](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) ⭐️ 8.0/10

英伟达首席执行官黄仁勋宣布，公司将战略性地转型为一家前沿人工智能模型公司，并计划在芯片端到端流通中存在疑问的领域将硬件销售模式变更为租赁性质的订阅制。这一转变标志着这家长期主导 AI 硬件市场的企业开始向软件与服务领域拓展，并可能使其与现有的部分大模型客户形成直接竞争。

hackernews · theanonymousone · 12月24日 11:33 · [社区讨论](https://news.ycombinator.com/item?id=51036170)

**「背景」** 近年来，英伟达凭借在人工智能硬件领域的统治地位占据了市场核心，但也面临着出口管制、供应链追踪要求以及大客户自研芯片等多重压力。

**「社区讨论」** 评论者指出，英伟达此举不仅试图将监管和市场追踪需求转化为新的增长引擎，还可能由于与 OpenAI 和 Anthropic 等大模型客户形成竞争而带来风险。同时，有观点认为人才储备将是英伟达向模型公司转型的一大障碍，而其硬件订阅和机器人本地推理布局也将面临延迟、安全及供应链控制等现实考量。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51036170">Jensen Huang says Nvidia will now be a frontier AI model company</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/artificial-intelligence/mass-smuggling-of-nvidia-ai-gpus-could-be-the-underlying-cause-of-jensen-huangs-departure-analysts-claim-more-than-1-5-gigawatts-of-banned-chips-tracked-to-china-despite-export-controls">Mass smuggling of up to 1.5 million Nvidia AI GPUs... | Tom&#x27;s Hardware</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#hardware`, `#industry news`, `#business strategy`

---

<a id="item-tech-news-3"></a>
### [Rust 1.101.0 发布，带来逐函数优化注解与 SyncView 类型](https://lwn.net/Articles/1116414/) ⭐️ 8.0/10

Rust 项目已正式发布 1.101.0 版本。新版本引入了允许按函数更改编译器优化设置的注解，以及用于多线程数据传递的新包装类型 SyncView。此外，构建工具 cargo 现在使用 Git 命令行工具获取远程仓库，从而能够正确遵循用户的全局 Git 配置。

rss · LWN.net · 12月24日 16:03

**「背景介绍」** Rust 是一种注重安全性与性能的系统编程语言，其编译器和包管理器 cargo 会定期发布新版本，以持续改进语言特性、并发支持和构建工具链。

**「影响与兼容性」** 开发者可以利用逐函数优化注解更精细地控制代码性能，并通过 SyncView 类型简化多线程编程中的数据共享。同时，cargo 对 Git 全局配置的支持改善了使用代理或自定义 Git 设置的开发环境体验。

**标签**: `#Rust`, `#Programming Languages`, `#Systems Engineering`, `#Software Development`

---

<a id="item-tech-news-4"></a>
### [Neutrino-2：260 亿参数推理模型压缩至 4.8GB](https://www.reddit.com/r/LocalLLaMA/comments/1ysfmfv/) ⭐️ 8.0/10

Neutrino-2 是一款拥有 264 亿参数的循环推理模型，经过压缩，其体积缩小 11 倍至 4.8 GB。该模型在九个基准测试中保留了官方发布版本 98.8% 的准确率，在无风扇 16 GB MacBook Air 上实现了超过 100 tok/s 的推理速度，在单张 H100 上达到了 2,073 tok/s，并通过 Fermion-KV 在 6.3 GB 内存下支持完整的 131K 上下文。

reddit · r/LocalLLaMA · nnxnnx · 12月24日 07:08

**「背景」** 大语言模型通常由于参数量庞大而面临较高的显存占用和硬件门槛，难以在消费级设备上高效运行。通过模型压缩技术和键值缓存（KV Cache）优化，可以在大幅减小内存占用的同时维持较高的推理速度与准确率。

**「影响」** 使用消费级硬件如 16 GB MacBook Air 的用户现在能够以高速度本地运行具备强大推理能力的中大型模型，而企业部署也可以在 H100 等硬件上获得极高的吞吐量。

**标签**: `#artificial intelligence`, `#machine learning`, `#model compression`, `#large language models`, `#hardware`

---

<a id="item-tech-news-5"></a>
### [Fireworks AI 评测：DeepSeek V4.1 Flash 编程得分比肩 GPT-6.3 Astra 且成本更低](https://fireworks.ai/blog/open-models-are-rapidly-changing-the-economics-of-building-ai-agents) ⭐️ 8.0/10

Fireworks AI 于 12 月 23 日发布评测显示，DeepSeek V4.1 Flash 在编程基准 DeepSWE 上取得 80% 的得分，与 GPT-6.3 Astra 的 77.8% 处于统计误差范围内。在单次尝试成本方面，DeepSeek V4.1 Flash 约为 0.16 美元，而 GPT-6.3 Astra 约为 6.98 美元，单次成本约为后者的 1/44。不过，稳定性仍是该开源模型的短板，若只计算每次尝试都完全解出的任务，Astra 仍然保持领先。上述成本计算仅包含推理费用，并不包含人工审核成本。

telegram · zaihuapd · 12月24日 03:00

**「背景介绍」** 随着大语言模型在软件工程领域的广泛应用，基准测试和推理成本成为衡量模型实用性的关键指标。DeepSWE 是用于评估模型编程能力的基准测试之一。

**「影响与兼容性」** 高性价比的开源编程模型为开发者和企业构建 AI 代理提供了成本大幅降低的选择，有望显著改变 AI 应用开发的经济成本结构。

**标签**: `#Artificial Intelligence`, `#Machine Learning`, `#Large Language Models`, `#Cost Efficiency`, `#Benchmarking`

---

<a id="item-tech-news-6"></a>
### [Jeff Geerling 成功在 ARM 平台上构建搭载 AMD RDNA3 GPU 驱动的黑苹果](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) ⭐️ 7.0/10

技术爱好者 Jeff Geerling 成功构建了一台基于 ARM 架构的黑苹果（Hackintosh），并在其中为 AMD RDNA3 系列 GPU 实现了自定义的 Metal 驱动。这一项目打破了苹果转向 Apple Silicon 芯片以及逐步淘汰英特尔支持后，传统黑苹果社区面临的技术停滞。该项目主要面向硬件极客与逆向工程研究人员，其实际应用场景较为小众。

hackernews · trollied · 12月24日 15:42 · [社区讨论](https://news.ycombinator.com/item?id=51039008)

**「背景」** Hackintosh 传统上指在非苹果硬件上运行 macOS 的非官方系统，在苹果转向 Apple Silicon 芯片并逐步停止对英特尔处理器支持后，此类项目的生存空间一度受到严重挤压。

**「影响」** 该项目证明了在非官方的 ARM 硬件上运行 macOS 并驱动现代显卡的技术可行性，为探索苹果封闭图形栈（Metal）的开发者提供了新的研究案例。

**「社区讨论」** 评论区对此项目的技术难度和极客精神表示赞叹，并指出由于 Metal 缺乏公开规范，编写此类驱动极具挑战性；同时也有用户指出，在苹果定制芯片生态下，黑苹果的生存空间虽然受到挤压，但并未完全消亡。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://appleinsider.com/articles/26/12/24/arm-hackintosh-with-128-cores-hints-at-what-mac-pro-could-have-been">ARM Hackintosh with 128 cores shows Mac Pro&#x27;s lost potential</a></li>

</ul>
</details>

**标签**: `#hackintosh`, `#arm`, `#gpu-drivers`, `#hardware`, `#apple`

---

<a id="item-tech-news-7"></a>
### [LWN.net 周刊发布 2026 年 12 月 24 日刊](https://lwn.net/Articles/1114481/) ⭐️ 7.0/10

LWN.net 发布了 2026 年 12 月 24 日的周刊，内容涵盖 2026 年度回顾、即将推出的 Git 3.0 以及 FUSE 挂载机制。此外，本期还报道了 OpenTelemetry 的贡献情况、Python 的可迭代对象与迭代器，以及 Forgejo 安全漏洞、Linux Mint 27 和 curl 的最新开发进展。

rss · LWN.net · 12月24日 02:04

**「背景」** LWN.net 是聚焦于 Linux 内核及开源软件生态的高质量技术周刊，定期汇总并深入分析开源社区的重要版本发布、安全公告与架构演进。

**标签**: `#Linux`, `#Open Source`, `#Git`, `#Security`, `#Software Engineering`

---

<a id="item-tech-news-8"></a>
### [腾讯混元发布开源模型 Hy4.1 flash](https://www.reddit.com/r/LocalLLaMA/comments/1ysct4r/) ⭐️ 7.0/10

腾讯混元于 12 月 24 日发布并开源了 Hy4.1 flash 模型。该模型总参数量为 2200 亿（包含 640 亿 Engram 参数），每个 token 仅激活 120 亿参数，支持图文输入与 100 万 token 上下文。其 OSWorld 2.1 任务成功率达 74.9%，较前代 Hy4 flash 提升 6.8 个百分点，且定价保持不变。

reddit · r/LocalLLaMA · Bestlife73 · 12月24日 04:26

**「背景」** 腾讯此前已推出过 Hy4 flash 模型，主打高效能与性价比，本次发布的 Hy4.1 flash 在此基础上重点补强了日常办公、前端开发和电脑操作能力。

**「影响」** 根据社区反馈，LM Arena 排行榜显示该模型表现与 Gemini 3.8 flash 相当，部分用户表示其在特定智能体与电脑操作任务中展现出较强的实用性，但也有用户反映该模型运行速度偏慢并呼吁优化。

**「社区讨论」** Reddit 社区对该开源模型的发布反响热烈，多位用户讨论了其 220B 总参数与 12B 激活参数的混合架构规模，并将其与 Qwen、DeepSeek 等近期模型在日常开发和代理任务中的使用体验进行了对比。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`

---

<a id="item-tech-news-9"></a>
### [OpenAI 为 ChatGPT 和 Codex 推出声音生成功能，Go 及以上付费用户可用](https://deploymentsafety.openai.com/sound) ⭐️ 7.0/10

OpenAI 为 ChatGPT 和 Codex 推出了一项由新模型驱动的声音生成功能，面向 Go 及该级别以上的付费用户开放。该功能允许用户通过文字描述生成音效、环境声、器乐和语音，但不支持对已有录音进行编辑。在安全性方面，系统在生成前后各进行一道内容审查，并在生成的音频中嵌入了谷歌 DeepMind 的 SynthID 水印。OpenAI 公布的数据显示，其对自残和性内容的综合拦截率分别达到了 96.3% 和 96.6%。

telegram · zaihuapd · 12月24日 04:16

**「背景」** 此前，ChatGPT 和 Codex 主要提供基于文本和代码的交互能力，多模态生成则多见于图像及语音对话场景。 SynthID 是谷歌 DeepMind 开发的数字水印技术，常用于在生成式 AI 内容中嵌入不可见的追踪标识以辨别其来源。

**「影响」** Go 及以上付费级别的 ChatGPT 和 Codex 用户现在可以直接在工作流中利用文字描述生成所需的音效或器乐内容。

**标签**: `#artificial intelligence`, `#audio generation`, `#openai`, `#machine learning`, `#product release`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国宣布中美贸易休战协议延长六个月](https://www.zaobao.com.sg/news/world/story20261224-10199781) ⭐️ 8.0/10

美国财政部长贝森特于 12 月 23 日宣布，中美贸易休战协议再延长六个月至 2027 年 7 月 10 日，继续维持较低关税与放宽出口限制。中方暂未证实该消息。

telegram · zaihuapd · 12月24日 01:32

**「背景」** 该协议最初于 2025 年 10 月达成，旨在通过维持较低关税和放宽稀土等出口限制来避免对经济造成干扰，今年 9 月曾被延期至 2027 年 1 月。

**标签**: `#US-China Relations`, `#Trade Policy`, `#Tariffs`, `#Geopolitics`, `#Global Economy`

---

<a id="item-finance-news-2"></a>
### [央视曝光社保挂靠代缴黑灰链条](https://mp.weixin.qq.com/s/rMYOjaqA80SR5aFkHUHYpA) ⭐️ 7.0/10

央视新闻于 12 月 23 日报道称，有中介机构在网络平台公开以每月 180 元的服务费，为无真实劳动关系的个人提供社保挂靠代缴并伪造工资流水服务。

telegram · zaihuapd · 12月24日 03:26

**「背景介绍」** 社保指社会保险，是国家为保障公民年老、疾病、工伤等情况下的基本生活而建立的强制性保险制度。依照法律规定，以虚构劳动关系的方式参保属于违法行为，违规记录将被清退作废，骗领待遇者还将面临资金追缴及罚款。

**「影响分析」** 这一曝光行动将促使监管部门加大对虚构劳动关系参保行为的打击力度，并提醒广大无固定工作单位的参保人员防范合规与资金风险。

**标签**: `#social security`, `#regulatory compliance`, `#employment`, `#fraud prevention`, `#policy`

---