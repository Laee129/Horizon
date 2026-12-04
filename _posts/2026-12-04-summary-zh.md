---
layout: default
title: "Horizon Summary: 2026-12-04 (ZH)"
date: 2026-12-04
lang: zh
---

> 从 39 条内容中筛选出 17 条重要资讯。

---

**科技新闻**
1. [MiniMax 发布 MiniMax-M4 原生多模态 MoE 模型](#item-tech-news-1) ⭐️ 8.0/10
2. [Cloudflare 计划于 2027 年实现全面后量子加密](#item-tech-news-2) ⭐️ 8.0/10
3. [Prelude 9B：开源欧洲大语言模型发布](#item-tech-news-3) ⭐️ 8.0/10
4. [开源权重模型落后闭源模型多远](#item-tech-news-4) ⭐️ 8.0/10
5. [Tailscale v1.106 引入后量子密钥交换功能](#item-tech-news-5) ⭐️ 8.0/10
6. [NixOS 26.11 版本正式发布](#item-tech-news-6) ⭐️ 8.0/10
7. [Anthropic 通过 AWS AI Factories 开放 Claude 本地部署](#item-tech-news-7) ⭐️ 8.0/10
8. [在单张 RTX 4090 上运行未修改的 DeepSeek-v4.1-Flash](#item-tech-news-8) ⭐️ 7.0/10
9. [Superlogical 的终端工具 Rex 现已向公众全面开放](#item-tech-news-9) ⭐️ 7.0/10
10. [SemiAnalysis：Claude 与谷歌 200 美元 AI 订阅等效 API 价值超 1 万美元](#item-tech-news-10) ⭐️ 7.0/10
11. [工信部拟出台强制性国标禁止人形机器人诱导用户产生情感依赖](#item-tech-news-11) ⭐️ 7.0/10
12. [深度求索发布 AI 系统性风险管理政策设定开源模型三档标准](#item-tech-news-12) ⭐️ 7.0/10

**科技博客**
1. [Day-0 vLLM Support for Qwen4-35B-A3B](#item-tech-blog-1) ⭐️ 8.0/10

**财经新闻**
1. [美国商品期货交易委员会拟收紧预测市场监管](#item-finance-news-1) ⭐️ 8.0/10
2. [加密货币政治捐赠者向特朗普媒体公司提供 4.5 亿美元贷款](#item-finance-news-2) ⭐️ 8.0/10
3. [美国简化电力与基建审批](#item-finance-news-3) ⭐️ 8.0/10
4. [福特因排气系统缺陷召回近 80 万辆汽车](#item-finance-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [MiniMax 发布 MiniMax-M4 原生多模态 MoE 模型](https://github.com/MiniMax-AI/MiniMax-M4) ⭐️ 8.0/10

MiniMax 于 12 月 3 日发布了技术报告，推出了总参数达 2.74 万亿、每 token 激活 660 亿的原生多模态 Mixture-of-Experts 模型 M4，支持 100 万 token 上下文窗口。官方称其在华为升腾 950DT 上实现了单芯片解码吞吐 1589 tps、每用户 100 tps 的运行性能，但截至目前模型权重尚未正式公布。该模型在长周期编程和智能体任务上表现居开源模型前列。

hackernews · cmrdporcupine · 12月3日 15:52 · [社区讨论](https://news.ycombinator.com/item?id=50747624)

**「背景」** 混合专家模型（MoE）通过在处理每个 token 时仅激活网络的一部分，能够在大幅增加总参数规模的同时保持相对较低的计算成本，因而在大语言模型中得到了广泛应用。

**「影响」** M4 在国产硬件（如华为升腾 950DT）上展示了极高的推理效率与吞吐量，为大型模型在非 NVIDIA 硬件上的部署提供了备受关注的性能参考。

**「社区讨论」** 评论者对 M4 在华为升腾芯片上实现的极高服务吞吐与成本效率感到震惊，但也有用户指出此前版本（M2 和 M3）在实际编程应用中的表现不如预期，建议对其实际效用保持谨慎。

**标签**: `#artificial intelligence`, `#machine learning`, `#mixture of experts`, `#open source`, `#hardware systems`

---

<a id="item-tech-news-2"></a>
### [Cloudflare 计划于 2027 年实现全面后量子加密](https://blog.cloudflare.com/project-quantum-leap/) ⭐️ 8.0/10

Cloudflare 宣布计划在 2027 年将其整个基础设施过渡到完全采用后量子密码学标准。首席执行官 Matthew Prince 援引了包括亚马逊、Anthropic、苹果、谷歌、微软、OpenAI 和甲骨文在内的多方联合声明，强调了向后量子标准过渡的紧迫性。该计划旨在应对未来面临的密码学安全威胁。

hackernews · jupenur · 12月3日 12:26 · [社区讨论](https://news.ycombinator.com/item?id=50744609)

**「背景」** Cloudflare 此前设定的全面过渡到后量子密码学的最后期限为 2029 年，这一期限在近期因人工智能加速研究带来的紧迫感而被提前。

**「影响与兼容性」** 使用 RSA 或椭圆曲线密码学的系统面临潜在安全风险，组织和开发者需要积极规划向后量子标准迁移。不依赖 Cloudflare 的独立项目和去中心化基础设施也需要自行推进兼容后量子安全的工作。

**「社区讨论」** 社区讨论对官方声明的框架和技术逻辑提出了质疑。评论者指出，后量子算法原本是为抵抗量子计算机设计的，并对人工智能时代的密码分析能力是否能破解这些算法表示困惑，同时也有人提醒非 Cloudflare 用户需要保持警惕并独立推进去中心化安全。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.cloudflare.com/project-quantum-leap/">Cloudflare will be fully post-quantum in 2027 | Cloudflare Blog</a></li>

</ul>
</details>

**标签**: `#security`, `#cryptography`, `#post-quantum`, `#cloudflare`, `#infrastructure`

---

<a id="item-tech-news-3"></a>
### [Prelude 9B：开源欧洲大语言模型发布](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 8.0/10

Prelude 9B 作为一款完全开源的欧洲大语言模型正式发布，采用 Apache 2.0 许可证。该发布提供了完整的训练制品，包括基础模型、预退火与后退火检查点、中间检查点、训练数据、配置代码、Weights &amp; Biases 训练日志以及评估结果。

hackernews · magru · 12月3日 17:32 · [社区讨论](https://news.ycombinator.com/item?id=50749376)

**「背景」** 近年来，欧洲在人工智能领域积极推进自主可控的开源大模型发展，以提升欧洲的技术主权并减少对外部闭源模型的依赖。

**「影响」** 研究人员和开发者能够获得该模型的完整训练透明度与全套开源组件，从而便于审计、复现以及在此基础上进行二次开发。

**「社区讨论」** 社区评论对该模型完全公开训练数据和日志的极高透明度表示赞赏，并认为这有助于欧洲的技术主权；不过也有声音质疑此类项目的实际影响力或其背后的资金动机。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`, `#hardware`

---

<a id="item-tech-news-4"></a>
### [开源权重模型落后闭源模型多远](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) ⭐️ 8.0/10

Sebastian Raschka 发表了一篇分析文章，探讨了当前开源权重模型与闭源人工智能模型之间的性能差距。文章通过评估各类模型的基准表现，梳理了开源社区在追赶顶尖专有大模型方面所处的实际进展。分析指出，尽管存在资源和信息不对称，开源方案仍保持了紧密的追赶态势。

hackernews · ModelForge · 12月3日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=50748168)

**「背景」** 长期以来，人工智能行业一直由少数闭源实验室主导前沿模型的研发，而开源权重模型则通过学术界和开源社区的努力不断缩小与闭源模型在能力、架构和性能上的鸿沟。

**「社区讨论」** 评论区讨论了盲目追求基准跑分测试的局限性，并指出实际应用中许多一到两年前的模型配合正确护栏已经完全够用。部分网友提到，闭源实验室也在反向吸收开源创新，而低成本的 API 和开源选项已经能满足许多用户的日常需求。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`

---

<a id="item-tech-news-5"></a>
### [Tailscale v1.106 引入后量子密钥交换功能](https://tailscale.com/blog/pqc-key-exchange) ⭐️ 8.0/10

Tailscale v1.106 版本正式引入了后量子密钥 exchange（密钥交换）功能，旨在保护传输中的数据免受未来量子解密威胁。该实现通过提供抗量子攻击的临时密钥交换来应对“先收集后解密”（HNDL）威胁，不过评论指出其并未覆盖 WireGuard 噪声握手提供的全部安全属性，且可能面临超出防护范围的中间人攻击。

hackernews · tatersolid · 12月3日 18:29 · [社区讨论](https://news.ycombinator.com/item?id=50750276)

**「背景」** WireGuard 使用 Noise 协议框架进行密钥交换，在提供高效加密的同时，也面临未来量子计算机可能带来的“现在截获、以后解密”等密码学威胁。

**「影响」** 非企业及普通用户可以利用 Tailscale 隧道将原本不支持后量子加密的应用包裹其中，从而在通过不安全的传输基础设施时获得针对“先收集后解密”攻击的缓解保护。

**「社区讨论」** 社区讨论主要集中在协议的实现细节上，用户 tptacek 指出该机制提供了抗量子攻击的临时密钥交换，但其架构无法防止超出 HNDL 威胁范围的中间人攻击；同时也有评论批评其网站隐私偏好设置默认勾选分析与广告并增加退出难度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://daily.dev/posts/post-quantum-key-exchange-in-tailscale-v1-106-02odwhknp">Post-quantum key exchange in Tailscale v1.106 - daily.dev</a></li>

</ul>
</details>

**标签**: `#security`, `#cryptography`, `#networking`, `#tailscale`, `#post-quantum`

---

<a id="item-tech-news-6"></a>
### [NixOS 26.11 版本正式发布](https://nixos.org/blog/announcements/2026/nixos-2611/) ⭐️ 8.0/10

声明式 Linux 发行版 NixOS 26.11 已正式发布。此次更新带来了大规模的软件包变动，其中包含约 8000 个新增软件包、25000 个更新软件包以及 3000 个移除的软件包。

hackernews · lostmsu · 12月3日 19:24 · [社区讨论](https://news.ycombinator.com/item?id=50751083)

**「背景」** NixOS 是一个基于 Nix 包管理器的 Linux 发行版，主打完全可重现的系统配置和声明式管理，通过内置的回滚机制来保障系统稳定性。

**「社区讨论」** 社区用户对庞大的软件包变动数量表达了赞赏，同时也对如此密集的更新是否会影响软件包的整体质量和稳定性存有一定顾虑。另有评论指出，其内置的回滚机制让用户在进行系统实验时更具安全感。

**标签**: `#NixOS`, `#Operating Systems`, `#Linux`, `#Open Source`, `#Software Engineering`

---

<a id="item-tech-news-7"></a>
### [Anthropic 通过 AWS AI Factories 开放 Claude 本地部署](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) ⭐️ 8.0/10

12 月 2 日，Anthropic 宣布获准地区的企业现已可通过 AWS AI Factories 在自有数据中心运行 Claude。模型推理全程在本地完成，输入和输出数据不会离开企业数据中心。亚马逊云科技负责搭建和运营专用基础设施，企业则提供机房、电力和冷却设施，并通过 Amazon Bedrock 使用 Claude。

telegram · zaihuapd · 12月3日 07:00

**「背景」** 企业在采用生成式人工智能时，往往面临严格的数据隐私合规要求，通常需要将敏感的工作负载保留在私有基础设施中处理。

**「影响」** 有严格数据本地化需求的企业现在可以通过本地运行 Claude 来满足合规要求，同时借助 Amazon Bedrock 获得模型能力。

**标签**: `#Artificial Intelligence`, `#Cloud Computing`, `#Enterprise Software`, `#Infrastructure`

---

<a id="item-tech-news-8"></a>
### [在单张 RTX 4090 上运行未修改的 DeepSeek-v4.1-Flash](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) ⭐️ 7.0/10

技术人员探索了如何在单张消费级 RTX 4090 GPU 上运行未修改的大型语言模型 DeepSeek-v4.1-Flash。该方案主要依赖大规模的内存（RAM）卸载技术，在消费级显卡硬件上实现了大模型推理。由于需要配合庞大的系统内存，该方法引发了关于硬件成本与性能的讨论。

hackernews · bobbitybobob · 12月3日 20:30 · [社区讨论](https://news.ycombinator.com/item?id=50751970)

**「背景」** 在资源有限的消费级硬件上运行大语言模型时，显存往往成为主要瓶颈。内存卸载（RAM offloading）允许系统将暂时用不到的模型权重存放在主机内存中，从而突破单卡显存容量的物理限制。

**「社区讨论」** 社区讨论指出这种极限内存卸载方案需要配置数显乃至高达 500GB 的内存，并对 NVMe 卸载及其他多卡或量化配置方案（如结合 Project Maya）的实际解码吞吐量进行了经验分享与对比。

**标签**: `#artificial intelligence`, `#machine learning`, `#hardware`, `#large language models`, `#inference optimization`

---

<a id="item-tech-news-9"></a>
### [Superlogical 的终端工具 Rex 现已向公众全面开放](https://www.superlogical.com/updates/rex-available-to-everyone) ⭐️ 7.0/10

Superlogical 推出的 Rex 终端工具已正式结束测试阶段，面向所有用户公开发布，支持跨多个平台使用。联合创始人 Mitchell Hashimoto 及社区用户确认其提供客户端与服务端支持，涵盖 Mac、Windows、Linux、iOS 及 Android 等系统。该工具在连接性、多设备协同以及代理技能（Agent skills）支持方面带来了显著升级。

hackernews · kylebarron · 12月3日 17:20 · [社区讨论](https://news.ycombinator.com/item?id=50749139)

**「背景」** 终端复用器将终端前端与复用器后端结合，允许用户在不同设备间保持和恢复持久会话。

**「社区讨论」** Hacker News 社区用户对该工具的实际定位和应用场景展开了讨论，部分测试用户称赞其移动端连接体验以及代理程序自动创建和管理窗口的功能是一大升级。同时，也有用户对其具体的使用场景表达了困惑，并对闭源终端的隐私和安全性表示了担忧。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.superlogical.com/updates/rex-available-to-everyone">Rex is now available to everyone — Superlogical</a></li>
<li><a href="https://techloghub.com/products/rex">Rex - Fast, persistent terminal multiplexer from Superlogical</a></li>

</ul>
</details>

**标签**: `#developer tools`, `#terminal`, `#software engineering`, `#connectivity`, `#open source`

---

<a id="item-tech-news-10"></a>
### [SemiAnalysis：Claude 与谷歌 200 美元 AI 订阅等效 API 价值超 1 万美元](https://x.com/SemiAnalysis_/status/2128294227326926985?a=cUIJ6HawpKiDaIyit9Q&amp;amp;s=20) ⭐️ 7.0/10

SemiAnalysis 测算显示，Anthropic 和谷歌月费 200 美元的 AI 订阅在主力模型下的官方 API 等效价值均超过 1 万美元。其中，使用 Opus 5.5 的 Claude Ultra 月度额度值为 11,726 美元（为月费的 58.6 倍），使用 Gemini 4 Neon 的谷歌 AI Ultra\(20x\)为 10,436 美元（为 52.2 倍），而同价位的 ChatGPT Pro 200 在 GPT-6.2 Sol 上仅为 4,484 美元（为 22.4 倍）。切换到更高级的旗舰模型时，各家的等效额度会大幅缩水，且 OpenAI 此前在 11 月 26 日修复计费漏洞已导致 ChatGPT Pro 的等效价值进一步缩水。

telegram · zaihuapd · 12月3日 08:35

**「背景」** 随着各大 AI 厂商推出面向高阶用户的 200 美元月费订阅计划，其包含的使用额度与底层 API 标价之间的经济账受到行业关注。此前，OpenAI 曾在 11 月 26 日修复了少扣用量的计费漏洞，调整了相关额度的消耗计算方式。

**「影响」** 高强度依赖大模型 API 或考虑转向高阶订阅服务的开发者和企业，需要根据主力模型与旗舰模型的额度缩水差异重新评估成本效益。

**标签**: `#artificial intelligence`, `#machine learning`, `#API economics`, `#LLM`

---

<a id="item-tech-news-11"></a>
### [工信部拟出台强制性国标禁止人形机器人诱导用户产生情感依赖](https://app.xinhuanet.com/news/article.html?articleId=202612027f09109049264d8aaa8a5003807d8d86) ⭐️ 7.0/10

中国工业和信息化部拟就人形机器人强制性伦理国家标准公开征求意见，计划通过立法限制机器人的情感陪伴功能，并禁止其诱导用户产生情感依赖。拟议标准覆盖机器人的整个生命周期，具体涉及数据隐私、算法、人机交互、社会公平和问责机制。方案要求机器人开机期间必须持续表明身份，亲密身体接触须经用户明确确认，用户可一键关闭情感模式，且生物识别数据须加密存储并在报废时不可逆清除。

telegram · zaihuapd · 12月3日 13:04

**「背景」** 随着人工智能和人形机器人技术的快速发展，人机交互中的情感陪伴和心理依赖问题逐渐引起监管部门的关注。此前相关领域多依赖行业自律或伦理指南，缺乏统一的强制性国家标准来规范产品设计与数据安全。

**「影响」** 相关人形机器人制造商在设计和开发产品时，必须调整算法与交互逻辑以合规，这可能改变当前以情感陪伴为卖点的机器人产品设计方向。

**标签**: `#robotics`, `#ai ethics`, `#regulation`, `#human-computer interaction`

---

<a id="item-tech-news-12"></a>
### [深度求索发布 AI 系统性风险管理政策设定开源模型三档标准](https://fe-static.deepseek.com/chat/transparency/a683d4a380e91fbd5582f08ac33b1afc314e51b3d335c5bdf1827cf536498e18.pdf) ⭐️ 7.0/10

深度求索发布了 AI 系统性风险管理政策摘要，对模型权重开源以及网页和 API 服务进行分别评估，并在四个风险领域按 L1 至 L3 进行分档管理。政策规定所有拟开源模型必须在关闭服务层防护后接受评测，其中 L1 模型可直接公开权重，L2 及以上模型公开权重需经伦理委员会批准，而达到或超过前沿水平的 L3 模型还需通过红线分析确认安全裕度并记录依据。

telegram · zaihuapd · 12月3日 14:18

**「背景」** 随着大语言模型和开源生态的快速发展，业界对模型权重公开可能带来的安全隐患与系统性风险日益关注，各大 AI 实验室开始逐步建立针对模型安全与开源发布的治理框架。

**「影响」** 使用和贡献该组织开源模型的开发者与研究人员需要遵循更为严格的分级安全评测和审批流程，特别是达到 L2 和 L3 标准的模型在获取开源权重时将受到伦理审查与红线安全裕度的限制。

**标签**: `#artificial intelligence`, `#risk management`, `#open source`, `#model weights`, `#AI governance`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [Day-0 vLLM Support for Qwen4-35B-A3B](https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b) ⭐️ 8.0/10

rss · vLLM Blog · 12月4日 00:00

**「背景」** Qwen4-35B-A3B 作为 Qwen4 系列的首款开源多模态混合专家模型，结合了 35B 的总参数量与 3B 的活跃参数量、庞大的 N-gram 嵌入表及多 Token 预测（MTP）模块。要在单张 GPU 上流畅支撑其原生 1M 长度的上下文，必须解决巨大的内存占用与小模型带来的高昂内核启动开销问题。

**「方案」** 作者指出，vLLM 通过将 20B 的 N-gram 嵌入表卸载至主机内存，并借助 FlashInfer 在 10 个 Qwen Sparse Attention 层中采用 NVFP4 稀疏注意力机制，成功将 1M 上下文的 KV 缓存缩减至 8 GiB。针对 3B 活跃参数引发的性能瓶颈，vLLM 优化了多项关键技术：通过在 GPU 上进行原次元数据更新，使 MTP 的第 2 与第 3 阶段草稿步骤合并为一个 CUDA 图重放；将词表采样掩码跨流多处理器（SM）并行化以提高硬件利用率；并利用程序化依赖启动（PDL）技术重叠执行短且相关的内核链，从而掩盖等待延迟。

**「启示」** 该实践证明，通过结合内存卸载、针对性的稀疏量化与激进的内核调度优化，复杂的现代大模型架构完全能够在单卡上实现高效的 Day-0 推理服务。

**标签**: `#llm-serving`, `#vllm`, `#model-optimization`, `#cuda-graphs`, `#hardware-acceleration`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国商品期货交易委员会拟收紧预测市场监管](https://www.cnbc.com/2026/12/03/cftc-prediction-markets-incentives-marketing.html) ⭐️ 8.0/10

美国商品期货交易委员会（CFTC）于周四宣布了一项拟议规则，旨在限制预测市场平台上的奖励计划并规范营销行为，以更好地保护散户投资者。

rss · CNBC Finance · 12月3日 19:08

**「背景」** 预测市场是指允许用户对选举结果或经济数据等未来事件进行押注的衍生品交易平台。近年来，随着散户投资者参与度的不断上升，监管机构对部分平台涉嫌误导性的宣传手段以及高额奖励计划表示了担忧。

**「影响」** 新规一旦实施，将要求预测平台对其合作方的广告宣传承担责任，并在此之前接受监管机构对奖励计划的严格审查，这可能会增加相关企业的合规成本。

**标签**: `#CFTC`, `#prediction markets`, `#regulation`, `#retail trading`, `#derivatives`

---

<a id="item-finance-news-2"></a>
### [加密货币政治捐赠者向特朗普媒体公司提供 4.5 亿美元贷款](https://www.cnbc.com/2026/12/03/trump-media-coinbase-blockchain-crypto-loans.html) ⭐️ 8.0/10

两家在 2026 年中期选举中提供大量政治捐赠的加密货币公司向特朗普旗下媒体公司特朗普媒体与科技集团（Trump Media &amp; Technology Group）提供了总计 4.5 亿美元的比特币抵押贷款，帮助其偿还了一笔近 9 亿美元的债务到期款项。

rss · CNBC Finance · 12月3日 16:13

**「背景」** 特朗普媒体公司此前于 2025 年通过举债筹集资金大举投资加密货币，并在近期面临投资者要求收回资金的截止期限；在此之前，其新贷款方之一的 Coinbase 刚于 2026 年 11 月获得建立国家信托银行的最终有条件批准。

**「影响」** 这笔交易将特朗普的个人财务利益与加密货币行业进一步绑定，使曾向其阵营提供巨额政治捐赠的加密企业成为其媒体公司的债权人。

**标签**: `#Cryptocurrency`, `#Corporate Finance`, `#Political Donations`, `#Regulatory Policy`, `#Trump Media`

---

<a id="item-finance-news-3"></a>
### [美国简化电力与基建审批](https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-trump-signs-bipartisan-american-affordability-and-jobs-act-into-law/) ⭐️ 8.0/10

美国总统特朗普签署了《两党减负与就业法案》，放宽了发电站、输电网和管道等基础设施建设的监管，并缩短了环境审查时间。

telegram · zaihuapd · 12月4日 01:20

**「背景」** 该法案旨在通过精简行政审批流程来加快美国能源与电力设施的建设。

**「影响」** 数据中心运营商在此新规下必须承担全部的输电费用，而环保组织则批评该法案削弱了环境保护。

**标签**: `#Energy Policy`, `#Infrastructure`, `#Regulation`, `#US Economy`, `#Data Centers`

---

<a id="item-finance-news-4"></a>
### [福特因排气系统缺陷召回近 80 万辆汽车](https://weibo.com/1642634100/RugL85SYQ) ⭐️ 7.0/10

福特宣布因排气系统缺陷在全球范围内召回近 80 万辆汽车，其中包括美国市场的约 70.4 万辆。美国国家公路交通安全管理局表示，福特已获悉两起可能与该缺陷有关的死亡案例。

telegram · zaihuapd · 12月3日 15:35

**「背景」** 受影响的车辆为搭载 1.5 升发动机的部分 2020 至 2022 款锐际和 2021 至 2024 款烈马运动版，其催化器部件可能开裂并导致含一氧化碳的废气在发动机怠速时进入车厢。

**「影响」** 相关车辆的车主面临一氧化碳泄漏的安全隐患，需按照厂家安排进行召回检修。

**标签**: `#Ford`, `#Product Recall`, `#Automotive Industry`, `#Safety Regulation`

---