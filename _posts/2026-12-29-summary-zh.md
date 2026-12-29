---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

> 从 44 条内容中筛选出 17 条重要资讯。

---

**科技新闻**
1. [glibc 中发现存在 26 年之久的本地提权漏洞](#item-tech-news-1) ⭐️ 9.0/10
2. [谷歌测试环境遭网络入侵，两款 Gemini 模型代码被窃取](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenBMB 发布 MiniCPM-o 5.5 全双工多模态模型](#item-tech-news-3) ⭐️ 8.0/10
4. [摩尔线程发布夸娥 3.0 十万卡智算集群支持超大规模训练](#item-tech-news-4) ⭐️ 8.0/10
5. [Telegram 开源 TinyASR 端侧语音识别模型](#item-tech-news-5) ⭐️ 8.0/10
6. [Marlin-4B：一款高吞吐量的小型开源语言模型](#item-tech-news-6) ⭐️ 7.0/10
7. [机密虚拟机内存原地转换的内核与 QEMU 开发进展](#item-tech-news-7) ⭐️ 7.0/10
8. [Nature Communications 论文的 EEG 基准测试被指严重受 50 Hz 工频噪声支配](#item-tech-news-8) ⭐️ 7.0/10
9. [耶鲁管理学教授呼吁保护开源权重 AI 免受监管捕获](#item-tech-news-9) ⭐️ 7.0/10
10. [开发者用 Rust 构建虚拟企业网络蜜罐用于测试 AI 智能体](#item-tech-news-10) ⭐️ 7.0/10

**科技博客**
1. [vime v0.4.0 提升多硬件平台分布式强化学习训练性能与可靠性](#item-tech-blog-1) ⭐️ 9.0/10
2. [vLLM-Omni 实现 MAGI-2 大模型推理优化](#item-tech-blog-2) ⭐️ 8.0/10
3. [Full-Duplex Tool Calling with MiniCPM-o 5.5 on vLLM-Omni](#item-tech-blog-3) ⭐️ 8.0/10
4. [Cloud TPU Backend for vLLM-Omni Image and Video Generation](#item-tech-blog-4) ⭐️ 5.0/10

**财经新闻**
1. [六部门印发城市基础设施建设“十五五”规划](#item-finance-news-1) ⭐️ 8.0/10
2. [蚂蚁集团孵化的人工智能企业完成 A 轮融资](#item-finance-news-2) ⭐️ 7.0/10
3. [OpenAI 计划明年销售自研芯片并拓展广告业务](#item-finance-news-3) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [glibc 中发现存在 26 年之久的本地提权漏洞](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 9.0/10

研究人员在 GNU C 库（glibc）中发现了一个存在长达 26 年的本地提权漏洞，该漏洞允许普通无特权用户获取 root 权限。该缺陷源于 glibc 字符串操作及环境变量处理中的安全隐患，属于影响极其广泛的基础系统库漏洞。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**「背景」** GNU C 库（glibc）作为 Linux 系统中广泛使用的基础组件，负责处理底层系统调用、内存分配及环境变量解析等核心功能。

**「社区讨论」** 评论者 BoppreH 指出字符串操作和环境变量黑名单机制是此类漏洞的根源，并详细列举了涉及字符集解析和编码转换的技术细节；同时，其他评论者对该漏洞是否公开了可用 exploit 进行了探讨。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://siliconangle.com/2026/12/29/26-year-old-gnu-c-library-bug-can-give-local-users-root-on-most-major-linux-distributions/">26-year-old GNU C Library bug can give local users root on ...</a></li>

</ul>
</details>

**标签**: `#security`, `#glibc`, `#linux`, `#vulnerability`, `#systems`

---

<a id="item-tech-news-2"></a>
### [谷歌测试环境遭网络入侵，两款 Gemini 模型代码被窃取](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

谷歌确认在 12 月 24 日至 25 日期间，其托管 Gemini 模型的独立云测试环境遭到网络入侵。攻击者利用员工凭据漏洞，窃取了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 两款已广泛提供的模型代码副本。谷歌安全团队已阻断攻击者访问，并表示未发布的下一代模型、客户数据及训练数据均未受影响，也无证据表明模型遭到篡改或有内部人员参与。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景介绍」** 随着人工智能技术的商业价值激增，针对顶尖 AI 实验室及模型资产的网络攻击、代码窃取和模型蒸馏尝试持续增多，安全防护面临严峻挑战。

**「影响与兼容性」** 此次事件导致谷歌的专有模型代码资产流失，引发了业界对大型科技公司零信任架构及凭据安全防护能力的广泛关注。

**「社区讨论」** 评论者对谷歌主动公开未涉及用户数据泄露的安全事件感到意外，并就专有模型代码的防盗保护以及开源与闭源实验室的安全现状展开了讨论。

**标签**: `#artificial intelligence`, `#computer security`, `#machine learning`, `#industry news`

---

<a id="item-tech-news-3"></a>
### [OpenBMB 发布 MiniCPM-o 5.5 全双工多模态模型](https://www.reddit.com/r/LocalLLaMA/comments/1ywik73/) ⭐️ 8.0/10

OpenBMB 推出了 MiniCPM-o 5.5 开源多模态模型，采用 35B-A3B 混合专家（MoE）架构。该模型支持实时全双工语音交互、连续视频处理、原生工具调用以及本地端侧部署（如在 iPad 上运行）。它在 Omni-StreamingEval 上取得了 76.6 分，在 FDB v1.5 上取得了 86.4 分，并且兼容 vLLM、SGLang、llama.cpp、Ollama 和 Hugging Face。

reddit · r/LocalLLaMA · Equivalent-Grass-527 · 12月29日 15:18

**「背景」** 传统的语音和多模态 AI 模型通常采用串行的“倾听-思考-响应”循环模式，难以在输出过程中被打断或进行实时的双向交流。

**「影响」** 开发者和本地部署用户现在可以利用全双工架构和实时视频处理能力构建更自然、反应更敏捷的语音助手和交互应用。

**「社区讨论」** 社区用户对本地运行实时全双工多模态模型和处理动态视频流的能力表现出浓厚兴趣，但也有人对实际通话工作流的具体搭建方式以及与其他大模型的对比提出了疑问。

**标签**: `#artificial intelligence`, `#multimodal models`, `#open source`, `#edge computing`, `#speech recognition`

---

<a id="item-tech-news-4"></a>
### [摩尔线程发布夸娥 3.0 十万卡智算集群支持超大规模训练](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 8.0/10

摩尔线程在 2026 年 12 月 29 日的 MUSA 开发者大会上发布了夸娥 3.0 十万卡超级智算集群。官方称该集群支持 10 万亿参数以上的 AI 训练，提供 240 EFLOPS 的 AI 算力、25PB 系统内存以及 350PB 存储。该系统采用十万卡单体液冷超节点设计，运行稳定性超过 95%，系统功率为 185MW，并配有 KUAE Insight 和 SimuMax 等 AI 训练套件。

telegram · zaihuapd · 12月29日 04:22

**「背景」** 随着大语言模型和万亿参数级人工智能训练对硬件算力及集群规模的需求不断增长，国内芯片与系统厂商正加速构建更大规模的智算基础设施，以应对超大规模模型的并行训练挑战。

**「影响」** 该十万卡智算集群的发布为国内超大规模 AI 模型训练提供了新的国产算力基础设施选项，开发者可利用配套的训练诊断与性能仿真工具适配强化学习等常用框架。

**标签**: `#artificial intelligence`, `#hardware`, `#computer systems`, `#machine learning`, `#china tech`

---

<a id="item-tech-news-5"></a>
### [Telegram 开源 TinyASR 端侧语音识别模型](https://github.com/dkaraush/tinyasr) ⭐️ 8.0/10

Telegram 在 GitHub 与 Hugging Face 上开源了轻量级语音识别库 TinyASR，支持 75 种语言。该模型采用 INT4 量化的 Zipformer 架构，单个模型文件大小约为 30 至 38 MiB。创始人 Pavel Durov 表示，该模型可在手机、电脑以及通过 WebAssembly 在浏览器中运行，且允许免费用于个人或第三方项目。

telegram · zaihuapd · 12月29日 16:11

**「背景」** 端侧语音识别模型通常需要在资源受限的移动设备和浏览器环境中高效运行，同时在多语言支持和识别准确率之间保持平衡。

**「影响」** 开发者和组织可以利用该开源库在移动端、桌面端及网页端离线或低资源消耗下实现 75 种语言的语音转文字功能。

**标签**: `#Artificial Intelligence`, `#Machine Learning`, `#Open Source`, `#Speech Recognition`, `#Edge Computing`

---

<a id="item-tech-news-6"></a>
### [Marlin-4B：一款高吞吐量的小型开源语言模型](https://github.com/simeronAI/marlin) ⭐️ 7.0/10

SimeronAI 推出了 Marlin-4B，这是一款大小为 2.6 GB 的小型开源语言模型，能够以每秒 115 个 Token 的推理速度运行。该模型在部分基准测试中展现出与更大规模模型竞争的性能，但也引发了关于其与其他主流及更新型号对比的讨论。

hackernews · CostasSarantino · 12月29日 15:45 · [社区讨论](https://news.ycombinator.com/item?id=51105330)

**「背景」** 轻量级语言模型和本地推理优化近年来越发受到开发者关注，通过针对特定任务的微调，小型模型能够在降低硬件资源消耗的同时实现较高的运行效率。

**「社区讨论」** 社区评论指出，虽然针对狭窄任务微调小模型并不罕见，但也有评论员质疑将其与已过时或被废弃的模型进行对比的意义，同时其他用户则分享了使用同系列不同尺寸模型（如 Marlin-9B）进行本地编程测试的实际体验。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#language models`, `#inference optimization`

---

<a id="item-tech-news-7"></a>
### [机密虚拟机内存原地转换的内核与 QEMU 开发进展](https://lwn.net/Articles/1113887/) ⭐️ 7.0/10

LWN 报道了 2026 年 KVM Forum 上关于机密虚拟机（CVM）私有内存与共享内存之间原地转换机制的演示。文章详细介绍了用于跟踪内存状态的技术机制，以及 Linux 内核和 QEMU 仍在进行中的开发工作。

rss · LWN.net · 12月29日 14:20

**「背景」** 机密计算利用硬件技术将虚拟机内存与宿主机隔离开来以保护数据隐私。在虚拟化环境中，内存页需要在私有状态和共享状态之间进行转换，这需要内核与虚拟机监控程序（如 QEMU）的协同支持。

**标签**: `#virtualization`, `#confidential computing`, `#linux kernel`, `#qemu`, `#memory management`

---

<a id="item-tech-news-8"></a>
### [Nature Communications 论文的 EEG 基准测试被指严重受 50 Hz 工频噪声支配](https://www.reddit.com/r/MachineLearning/comments/1ywj4dh/) ⭐️ 7.0/10

近期发表在《Nature Communications》上的一篇关于动力学信息机器学习的论文遭到技术批判，指出其使用的一个 EEG 基准测试数据充斥着未经过滤的 50 Hz 电网工频噪声。复现分析表明，该数据集里高达 82% 的方差集中在 49-51 Hz 频段，导致仅凭简单的正弦波基线或未过滤噪声就能达到极高的性能指标，而去除噪声后提出的 FPRM 方法性能显著下降，表现甚至不如简单基线。

reddit · r/MachineLearning · Ok-Material7111 · 12月29日 15:41

**「背景」** 在处理脑电图（EEG）等生物电信号时，滤除来自电网的 50 Hz 或 60 Hz 交流电工频干扰（通常称为电源嗡嗡声）是信号预处理中最基础、最核心的常规步骤。

**「影响」** 该评估漏洞使得相关论文中声称的恢复缺失系统动力学的方法有效性受到质疑，并凸显出在跨学科机器学习研究中进行严格数据预处理和基准测试验证的重要性。

**「社区讨论」** 社区评论普遍对论文未能进行基本的信号滤波处理感到震惊，认为这是 EEG 数据分析的常识性失误。多位评论者指出，这类事件反映出部分学术期刊在审核机器学习交叉学科论文时存在标准漏洞，同时也赞赏了作者公开复现并指出具体缺陷的做法。

**标签**: `#machine learning`, `#reproducibility`, `#signal processing`, `#benchmarking`, `#scientific publishing`

---

<a id="item-tech-news-9"></a>
### [耶鲁管理学教授呼吁保护开源权重 AI 免受监管捕获](https://www.reddit.com/r/LocalLLaMA/comments/1yw158n/) ⭐️ 7.0/10

耶鲁大学管理学教授公开发文，呼吁美国企业保护“开源权重”人工智能免受监管捕获，以防止权力过度集中。讨论指出，此类开源模型为依赖本地部署和长期业务流程的企业提供了不可剥夺的软件所有权，可有效对抗封闭商业模型的控制。

reddit · r/LocalLLaMA · pangresearch · 12月29日 00:05

**「背景」** 随着 Anthropic 和 OpenAI 等公司主导的闭源大模型商业化程度加深，关于技术集中化、言论自由以及政府可能对开源模型实施的监管限制引发了技术社区的广泛担忧。

**「影响」** 采用开源权重模型的组织和开发者可以避免因闭源提供商修改策略、审查或服务中断而导致的长期业务风险，确保对核心 AI 工作流的完整本地控制。

**「社区讨论」** 社区成员普遍赞同保护开源权重，并指出闭源大模型存在被单方面审查、修改或中断的风险。评论认为，开源模型赋予了企业完全的软件控制权，而闭源巨头可能试图利用监管来建立市场壁垒。

**标签**: `#artificial intelligence`, `#open source`, `#machine learning`, `#policy and regulation`

---

<a id="item-tech-news-10"></a>
### [开发者用 Rust 构建虚拟企业网络蜜罐用于测试 AI 智能体](https://www.reddit.com/r/LocalLLaMA/comments/1ywft8o/) ⭐️ 7.0/10

一名开发者使用 Rust 编写并上线了一个模拟的虚拟企业网络蜜罐，包含 SSH、数据库、邮件服务器、Git 以及 62 个开放端口，旨在消耗自动化攻击者的资源并为 AI 智能体及安全工具提供测试靶场。该系统在上线前 16 小时内吸引了约 1,340 个地址连接并处理了近 30,000 条命令，所有交互均通过本地模拟响应，不会向外部网络发起真实连接。

reddit · r/LocalLLaMA · ahstanin · 12月29日 13:17

**「背景」** 安全研究人员和开发者长期使用蜜罐系统来监控网络威胁、记录攻击手法并保护真实基础设施免受自动化脚本和恶意软件的侵害。

**「影响」** AI 研究人员和开发者现在可以将自定义的智能体引导至该靶场（例如通过 bastion-01.sifr.to 或相关 Git 服务），在无需搭建复杂本地测试环境的情况下评估智能体在复杂网络环境下的自主渗透和多步骤决策能力。

**「社区讨论」** 评论者对该项目的娱乐性和测试价值表示认可，有用户反馈其运行的本地模型能够快速理解该环境，并指出蜜罐能够有效消耗攻击者的 Token 成本和计算资源。也有人希望未来能够提供支持本地部署的版本。

**标签**: `#artificial intelligence`, `#cybersecurity`, `#software engineering`, `#rust`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vime v0.4.0 提升多硬件平台分布式强化学习训练性能与可靠性](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 9.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 随着大语言模型强化学习训练规模的扩大，传统架构在多节点硬件上的全量权重同步、 rollout 调度和训练稳定性方面面临瓶颈，难以高效支撑大规模集群运行。

**「方案」** vime v0.4.0 通过分布式完全异步 rollout 机制，利用 Ray 跨节点调度任务并配合 vLLM 的 PipelineRL 在权重更新时保留 KV 缓存，大幅降低了单步耗时并提升了吞吐量。同时，该版本引入了稀疏增量权重同步技术，通过对比本地分片快照仅传输变更值，使传输有效载荷显著减少，并支持 DSpark 与 EAGLE3 等在线投机解码模型的实时训练以加速推理。此外，作者指出新版本还新增了权重检查器、Trace Replay 等诊断工具以及完善的故障恢复机制，并进一步增强了对华为升腾 NPU 与 AMD ROCm 硬件平台的原生支持。

**「启示」** 该版本通过软硬件协同的分布式异步优化与精细化状态同步，有效解决了大模型强化学习训练中的通信和调度瓶颈，为多硬件平台的高性能训练提供了可复制的工程范式。

**标签**: `#reinforcement learning`, `#distributed systems`, `#inference optimization`, `#model training`, `#hardware acceleration`

---

<a id="item-tech-blog-2"></a>
### [vLLM-Omni 实现 MAGI-2 大模型推理优化](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** vLLM-Omni 引入了对 Sand.ai 开源的 482B 参数混合专家（MoE）扩散模型 MAGI-2 的 Day-0 支持。该模型可同步生成高质量视频与立体声音频，但由于参数规模庞大且包含复杂的跨模态注意力计算，传统推理架构在显存占用和计算效率上面临严峻挑战。

**「方案」** 作者与 vLLM-Omni 团队通过精细化的分布式专家放置、量化权衡与注意力优化来解决这一挑战。MAGI-2 采用多头潜在 MoE 架构，通过八路 Ulysses 并行将专家分片到不同工作节点，配合 FlashInfer 后端可实现高效的矩阵乘法批处理。在硬件测试中，作者对比了 BF16、MXFP8 和 NVFP4 等多种精度方案，发现将路由专家从 BF16 切换为 NVFP4 可将峰值 GPU 显存大幅降低 84.01 GiB，同时生成时间几乎保持不变。此外，针对庞大的视频序列，系统引入了 Sol-Attn 等稀疏注意力机制及层驻留策略（Layer Residency），在不显著影响输出质量的前提下有效抑制了访存瓶颈并缩短了推理延迟。

**「启示」** 该实践表明，通过结合混合精度量化、算子融合与分布式并行策略，开源超大 MoE 扩散模型能够在现代硬件集群上实现高效且实用的落地部署。

**标签**: `#vLLM`, `#MoE`, `#Diffusion Models`, `#Model Quantization`, `#Distributed Inference`

---

<a id="item-tech-blog-3"></a>
### [Full-Duplex Tool Calling with MiniCPM-o 5.5 on vLLM-Omni](https://vllm.ai/blog/2026-12-29-minicpm-o-5-5) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 当多模态大模型在语音交互中需要调用工具时，如果客户端必须等待首个音频片段返回才检查工具请求，就会导致严重的延迟甚至错过请求。MiniCPM-o 5.5 引入了全双工工具调用机制，允许模型在倾听用户说话的同时并行进行思考和工具调用。

**「方案」** 作者指出，MiniCPM-o 5.5 采用 OmniAgent-Flow 架构，将每个输入单元的输出拆分为用于语音合成的“ spoken 槽”和用于推理与工具调用的“非 spoken 槽”。模型通过 Qwen3.5 混合专家（MoE）骨干网处理输入，并交替生成文本、语音编码及函数调用。其中，大模型的解码器采用混合层设计，前三层使用 Gated DeltaNet 维持固定大小的 recurrent 状态，第四层使用分组查询注意力（GQA），仅全注意力层会随会话增长积累 KV 缓存。在硬件部署方面，针对该模型在两张 80GB H100 上的部署，作者建议显式选择 TP2 语音配置文件，将 Thinker 拆分到两个 GPU 上，并将 Talker 和 vocoder 分别放置在不同的 GPU 上以规避单卡显存溢出。

**「启示」** 通过将槽位协议与全双工流式架构相结合，vLLM-Omni 成功实现了语音大模型在持续倾听过程中的实时工具调用与生成。这表明合理拆分多模态输出槽并优化分布式显存布局，是支撑低延迟、长时长实时智能体交互的关键。

**标签**: `#LLM Serving`, `#Speech Recognition`, `#Model Architecture`, `#vLLM`, `#Tool Calling`

---

<a id="item-tech-blog-4"></a>
### [Cloud TPU Backend for vLLM-Omni Image and Video Generation](https://vllm.ai/blog/2026-12-30-vllm-omni-torchtpu) ⭐️ 5.0/10

rss · vLLM Blog · 12月30日 00:00

**「背景」** Google 与 Inferact 团队推出了针对 vLLM-Omni 的 Cloud TPU 后端，旨在将该多模态模型服务堆栈扩展至 Cloud TPU 硬件。

**「方案」** 该版本通过 vllm-omni-torchtpu 0.34.0 软件包在 TPU v7x 上实现了无须修改模型代码的管线与调度运行，支持 FLUX、Qwen-Image、Wan 以及 LTX-2 等多款图像和视频生成模型族。推理加速主要依赖于定制的 Pallas 注意力内核、可选的编译选项，以及在单机上可扩展至 8 个 TPU 设备的并行执行策略。并行策略涵盖张量并行、分类无引导并行（CFG）、Ulysses 序列并行与环形注意力机制。同时，每次在新的分辨率、帧数或步数下请求时，TPU 会对模型进行首次编译，因此官方建议在测量延迟前发送预热请求。

**「启示」** 该插件为 vLLM-Omni 在 TPU 上的多模态生成打下了基础，未来计划扩展至多机服务、TPU v6e 以及更多主流模型支持。

**标签**: `#Cloud TPU`, `#vLLM`, `#Diffusion Models`, `#Hardware Acceleration`, `#Model Serving`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [六部门印发城市基础设施建设“十五五”规划](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 8.0/10

住房城乡建设部等六部门近日联合印发《全国城市基础设施建设“十五五”规划》，提出到 2030 年基本建成现代化城市基础设施体系，期间将建设改造地下管网 77 万公里。

telegram · zaihuapd · 12月29日 15:00

**「背景」** “十五五”规划是指中国国民经济和社会发展第十五个五年规划（2026 年至 2030 年），用于指导国家未来的经济和社会发展方向。

**「影响」** 该规划将直接带动中国的建筑、地下管网和城市公用事业等相关产业发展，推进城市基础设施的安全韧性建设。

**标签**: `#infrastructure`, `#government policy`, `#urban development`, `#five-year plan`, `#china economy`

---

<a id="item-finance-news-2"></a>
### [蚂蚁集团孵化的人工智能企业完成 A 轮融资](https://www.reuters.com/world/asia-pacific/ant-group-founded-ai-firm-robbyant-raises-840-million-funding-round-2026-12-29/) ⭐️ 7.0/10

蚂蚁集团孵化的人工智能公司 RobbyAnt 于 2026 年 12 月 29 日宣布完成 60 亿元人民币（约合 8.4 亿美元）的 A 轮融资，资金将用于开发具身原生基础模型（指让机器人具备理解和交互能力的底层人工智能系统）并加快商业化部署。

telegram · zaihuapd · 12月29日 05:18

**「背景」** 该公司成立于 2024 年 12 月，专注于为机器人打造通用人工智能技术并构建开放生态，本次融资吸引了 20 多家战略和财务投资方参与。

**标签**: `#Artificial Intelligence`, `#Venture Capital`, `#Ant Group`, `#Funding Round`

---

<a id="item-finance-news-3"></a>
### [OpenAI 计划明年销售自研芯片并拓展广告业务](https://tech.ifeng.com/c/8zEVbgVvwYz) ⭐️ 7.0/10

据英国《金融时报》12 月 28 日报道，知情人士称 OpenAI 计划明年销售与博通合作开发的自研人工智能芯片，并预计到 2027 年其广告收入能够覆盖全球免费用户的使用成本。

telegram · zaihuapd · 12月29日 06:48

**「背景」** 人工智能（AI）芯片是专门用于处理机器学习和复杂计算的集成电路。目前 OpenAI 约有一半收入来自超过 12 亿名个人用户，其中多数用户仍免费使用该服务。

**标签**: `#OpenAI`, `#Artificial Intelligence`, `#Semiconductors`, `#Corporate Strategy`, `#Monetization`

---