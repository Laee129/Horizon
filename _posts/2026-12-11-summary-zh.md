---
layout: default
title: "Horizon Summary: 2026-12-11 (ZH)"
date: 2026-12-11
lang: zh
---

> 从 51 条内容中筛选出 13 条重要资讯。

---

**科技新闻**
1. [OpenAI 发布旗舰模型 GPT-6.3 Astra](#item-tech-news-1) ⭐️ 10.0/10
2. [在大规模下演化策略：超越强化学习的大语言模型微调](#item-tech-news-2) ⭐️ 8.0/10
3. [全球护照、签证及移民系统曝出重大安全漏洞](#item-tech-news-3) ⭐️ 8.0/10
4. [围绕 TRACE 法案与开源大模型监管的讨论](#item-tech-news-4) ⭐️ 8.0/10
5. [密码学研究人员就人工智能模型与密码学研究发表联合声明](#item-tech-news-5) ⭐️ 8.0/10
6. [异构系统上的更优响应时间](#item-tech-news-6) ⭐️ 8.0/10
7. [Jank 编程语言正式更名为 ClojureNative](#item-tech-news-7) ⭐️ 7.0/10
8. [在单张 RTX 3060 上运行 Qwen4-35B-A3B 的本地部署与性能调优指南](#item-tech-news-8) ⭐️ 7.0/10
9. [Gemma-4-31B-Persona-Voice 与 open-cascade 构建开源本地语音对话流水线](#item-tech-news-9) ⭐️ 7.0/10
10. [UkisAI 发布 Swift Qwen 4 35BA3B 模型](#item-tech-news-10) ⭐️ 7.0/10

**财经新闻**
1. [美联储官员警告通胀恶化并暗示将进一步加息](#item-finance-news-1) ⭐️ 9.0/10
2. [中美人工智能竞争最新动态](#item-finance-news-2) ⭐️ 7.0/10
3. [香港转数快将接入银联二维码支付](#item-finance-news-3) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenAI 发布旗舰模型 GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 10.0/10

OpenAI 推出了旗舰模型 GPT-6.3 Astra，并于当天向 ChatGPT 及 Codex 的 Plus、Pro、Business、Edu、Enterprise 用户以及 API 开放。API 价格保持不变，维持每百万 token 输入 8 美元、输出 40 美元，同时 API 运行速度提升了 25%，Plus 等用户的用量也提高到上一代的 3 倍。该模型首次支持原生理解音视频，并引入了可持续工作数小时乃至 24 小时的持久模式（Persistent mode），在数学研究和编写高性能 AI 硬件内核（KernelGen）等基准测试中均有显著提升。

hackernews · sfkgtbor · 12月11日 18:57 · [社区讨论](https://news.ycombinator.com/item?id=50857431)

**「背景」** 在此次发布前，OpenAI 的前代主力模型在处理音视频等多模态内容时通常依赖转写或分离的流水线，且缺乏长时间独立自主运行并从失败中迭代的持久推理架构。

**「影响」** 对于开发者和企业用户而言，API 价格维持不变且速度加快，加之用量额度提升，使得在生产环境中部署高强度多模态及长时间推理任务的成本效益显著改善。

**「社区讨论」** 社区讨论普遍认为该模型在写作清晰度、意图理解及减少懒惰现象方面有明显改进，其中直接将音频处理为 token 的能力被评论者视为最重大的突破。同时，也有用户指出新增的 24 小时持久模式成本较高，仅适合在特定复杂问题中使用。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#multimodal AI`

---

<a id="item-tech-news-2"></a>
### [在大规模下演化策略：超越强化学习的大语言模型微调](https://arxiv.org/abs/2509.24372) ⭐️ 8.0/10

一项最新研究探讨了将演化策略扩展用于大语言模型微调的方法，旨在提供传统基于反向传播的强化学习之外的替代方案。该研究探索了利用演化策略来改进大模型，以期在并行处理和降低集群互连需求方面带来潜在优势。不过，目前该论文尚未公布具体的训练硬件要求及最小并行扰动数量。

hackernews · mrkn1 · 12月11日 17:12 · [社区讨论](https://news.ycombinator.com/item?id=50855968)

**「背景」** 传统的大语言模型微调通常依赖于基于梯度下降和反向传播的强化学习方法，这往往对集群的高带宽、低延迟互连以及显存存储优化器状态有较高要求。相比之下，演化策略通过对模型权重施加扰动并进行适应度评估来寻找更优解。

**「影响」** 如果该方法能够在实践中有效降低对非本地数据传输和显存的依赖，未来开发者可能仅需标准的数据中心互连甚至利用消费级 GPU，就能以较低的 VRAM 开销完成大模型的微调。

**「社区讨论」** 评论者认为这种方法对于微调阶段非常合乎逻辑，因为模型权重已经接近最终值，通过直接在收敛空间附近扰动来实现爬山搜索可能极大地减少非本地数据传输和 VRAM 占用。但也有人指出，作者未披露具体的硬件需求以及最少并行扰动数量，其实际落地效果仍有待观察。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#reinforcement learning`

---

<a id="item-tech-news-3"></a>
### [全球护照、签证及移民系统曝出重大安全漏洞](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) ⭐️ 8.0/10

安全研究员披露了全球护照、签证及移民系统中的重大漏洞，引发了紧急调查与广泛的新闻报道。相关安全事件涉及国家关键基础设施的安全性，并已引起多国政府的关注。

hackernews · matteason · 12月11日 08:17 · [社区讨论](https://news.ycombinator.com/item?id=50850084)

**「背景」** 该研究于 2026 年 12 月 10 日在伦敦举行的 Black Hat Europe 2026 会议上首次发布。

**「社区讨论」** 评论者指出此类关乎国家安全的系统常由多家不同的政府承包商开发，而招标规则和最低竞标要求可能导致了安全隐患。还有讨论认为，在漏洞未修复前，外国对手可能利用这些缺陷，这也引发了关于安全研究人员公开披露漏洞之权衡的讨论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://eaton-works.com/2026/12/10/god-mode-at-the-border/">God Mode at the Border : Compromising Global Passport, Visa, and...</a></li>

</ul>
</details>

**标签**: `#security`, `#vulnerabilities`, `#national security`, `#infrastructure`, `#government systems`

---

<a id="item-tech-news-4"></a>
### [围绕 TRACE 法案与开源大模型监管的讨论](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) ⭐️ 8.0/10

分析与讨论聚焦于提议中的 TRACE 法案，引发了外界对 Anthropic 等前沿 AI 实验室领导层可能试图通过立法限制开源权重语言模型的担忧。该讨论反映了技术社区对开源模型技术水平逼近前沿闭源系统之际，政策走向对开源生态潜在威胁的警惕。

hackernews · theorchid · 12月11日 12:28 · [社区讨论](https://news.ycombinator.com/item?id=50852005)

**「背景」** 随着开源大语言模型在能力上迅速缩小与商业前沿闭源模型的差距，围绕 AI 安全、开源权重分发以及是否需要通过立法进行监管的争论在行业和政策制定者中日益加剧。

**「社区讨论」** 评论者普遍认为，开源权力的崛起触动了商业前沿实验室的利益，促使人们担忧相关法案可能成为打击开源竞争的工具。部分参与者指出，尽管华盛顿存在游说压力，但也有国会 staffers 对限制开源持负面态度，且商业与技术界对开源模型的依赖形成了实质性的抗衡力量。

**标签**: `#artificial intelligence`, `#open source`, `#AI policy`, `#large language models`, `#industry regulation`

---

<a id="item-tech-news-5"></a>
### [密码学研究人员就人工智能模型与密码学研究发表联合声明](https://cryptography-letter.ai/) ⭐️ 8.0/10

一群密码学研究人员（包括多位 cirg.org 成员）发布了一份关于人工智能模型与密码学研究的联合声明。该声明引发了技术人员对安全性、监管以及开源权重的激烈讨论。

hackernews · johnwards · 12月11日 13:13 · [社区讨论](https://news.ycombinator.com/item?id=50852427)

**「背景」** 在此次公开信发布前夕，Anthropic 与 OpenAI 曾联合发表声明，称其研究人员在测试未发布的人工智能模型时，发现了一些威胁数字基础设施安全的密码学弱点，并因此宣布对使用其模型研究密码学安全实施新的限制。

**「社区讨论」** 评论区讨论激烈，部分评论者将此与 20 世纪 90 年代的“密码战争”相提并论，担忧学术研究放缓；另有观点认为开源权重模型更需保护，并指出相关机构和政府正施加压力以限制或控制人工智能在密码学中的应用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cryptography-letter.ai/">A Statement from Cryptography Researchers</a></li>
<li><a href="https://www.anthropic.com/news/joint-statement-cryptography">Joint statement from Anthropic and OpenAI on recent advances ...</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#artificial intelligence`, `#security`, `#open source`, `#policy`

---

<a id="item-tech-news-6"></a>
### [异构系统上的更优响应时间](https://lwn.net/Articles/1112689/) ⭐️ 8.0/10

Qais Yousef 推出了一组新的补丁系列，旨在改善异构系统上延迟敏感型任务的响应时间和调度。该补丁不仅确保任务能够快速运行，还致力于使其在正确的 CPU 上运行并以合适的频率操作。

rss · LWN.net · 12月11日 15:04

**「背景」** Linux CPU 调度器历经数十年的发展，先后引入了轮转阶梯死线调度器（RSDL）、完全公平调度器（CFS）、EEVDF 调度器以及可扩展调度器类等机制，其核心目标始终是为进程选择合适的 CPU 运行时间。

**标签**: `#Linux kernel`, `#CPU scheduler`, `#heterogeneous computing`, `#performance optimization`

---

<a id="item-tech-news-7"></a>
### [Jank 编程语言正式更名为 ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) ⭐️ 7.0/10

原生 Clojure 方言项目 jank 宣布正式更名为 ClojureNative。此次品牌重塑源于 Clojure 创始人 Rich Hickey 在 2026 年 Clojure Conj 大会上主动接洽项目作者并授予官方的 Clojure 名称及背书。该变动确立了其作为官方原生 Clojure 实现的地位。

hackernews · sourdecor · 12月11日 18:53 · [社区讨论](https://news.ycombinator.com/item?id=50857365)

**「背景」** jank 是一个旨在实现高性能和原生运行能力的 Clojure 编程语言方言。此前该项目一直以 jank 的名义进行开发和社区推广。

**「社区讨论」** 社区成员对此次更名反响热烈，普遍对项目获得官方认可表示祝贺和支持。作者本人表示虽然对旧名恋恋不舍，但能成为官方认可的本地 Clojure 方言是一项巨大的荣誉。

**标签**: `#Clojure`, `#ClojureNative`, `#Programming Languages`, `#Open Source`, `#Compilers`

---

<a id="item-tech-news-8"></a>
### [在单张 RTX 3060 上运行 Qwen4-35B-A3B 的本地部署与性能调优指南](https://www.reddit.com/r/LocalLLaMA/comments/1yi5so0/) ⭐️ 7.0/10

一篇针对消费级硬件的社区指南详细介绍了如何在单张拥有 12GB VRAM 的 RTX 3060 显卡及系统内存上高效运行 Qwen4-35B-A3B 模型。该指南记录了通过特定量化版本与推理引擎优化，实现高达每秒 195 个 token 的生成速度与每秒 2300 个 token 的预填充速度的技术方案。

reddit · r/LocalLLaMA · zyxciss · 12月11日 07:36

**「背景」** 在消费级显卡（如 12GB 显存的 RTX 3060）上运行数十亿参数的大型语言模型通常受限于硬件资源，社区开发者因此不断探索通过专门的量化方法、CPU-GPU 混合卸载和轻量化推理引擎来压榨硬件性能。

**「影响」** 拥有相似中低端硬件配置的开发者可以参考该方案在本地部署大模型，但在编译特定推理引擎版本时可能需要手动解决 CUDA 后端或计算能力（Compute Capability）兼容性问题。

**「社区讨论」** 社区成员对标题中极端的峰值速度指标提出了质疑，指出实际平均运行速度可能较低；同时，多位用户分享了通过更换量化版本（如 UD q6）和从源码编译引擎来解决兼容性错误的实践经验。

**标签**: `#Artificial Intelligence`, `#Machine Learning`, `#Local LLM`, `#Hardware Optimization`, `#Open Source`

---

<a id="item-tech-news-9"></a>
### [Gemma-4-31B-Persona-Voice 与 open-cascade 构建开源本地语音对话流水线](https://www.reddit.com/r/LocalLLaMA/comments/1yide9i/) ⭐️ 7.0/10

开发者推出了一种名为 Gemma-4-31B-Persona-Voice 与 open-cascade 相结合的开源本地语音对话方案，作为闭源实时语音模型（如 GPT-Live）的替代品。在盲测中，该本地流水线在通话选择中以 17 比 9 的成绩优于 GPT-Live。该方案允许通过简短的角色提示词来定制说话人的声音与风格。

reddit · r/LocalLLaMA · kvyb · 12月11日 14:53

**「背景」** 长期以来，实时语音交互多依赖云端闭源模型或复杂的串联流水线，而随着开源大模型和本地推理能力的提升，社区开始尝试将独立的语音识别、大语言模型和语音合成模块组合以实现更具拟真感的本地语音交互。

**「影响」** 开发者和本地 AI 爱好者无需依赖闭源云端服务，即可部署具备高度角色定制能力且逼真的本地实时语音交互系统。

**「社区讨论」** 社区成员对该项目的拟真度表示赞赏，但有评论指出其技术本质上仍是“语音转文本、文本转文本、文本转语音”的级联流水线，而非原生语音到语音模型。还有用户对其说话风格和多语言支持提出了讨论。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#speech-to-speech`, `#local LLM`

---

<a id="item-tech-news-10"></a>
### [UkisAI 发布 Swift Qwen 4 35BA3B 模型](https://www.reddit.com/r/LocalLLaMA/comments/1yik39x/) ⭐️ 7.0/10

开源社区发布了 UkisAI Swift Qwen 4 35BA3B 模型，采用 Apache 2.0 许可证。该模型实现了思考标记减少 54% 以及推理速度提升 2.5 倍，并在 Terminal-Bench 2.1、LiveCodeBench、AIME 2026 和 DeepSWE v1.1 等基准测试中超越了基底模型。

reddit · r/LocalLLaMA · Secure\_Recording\_472 · 12月11日 19:26

**「背景」** UkisAI 的 Swift 系列模型此前曾推出基于 Qwen3.8-27B 的版本并获得开发者广泛使用，而基础架构则来源于阿里巴巴发布的 Qwen4-35B-A3B 等大语言模型。

**「社区讨论」** 评论区对该版本的发布反响热烈，许多用户表示前代版本（如 Swift Qwen 3.8 27B）是他们的主力模型并期待尝试新版本。同时，部分用户反馈了量化版本兼容性问题（如缺少 ngram 表导致部分前端拒绝加载）以及部分下载链接失效的情况。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF">ukisai / Swift - Qwen 3.8-27B-GGUF · Hugging Face</a></li>
<li><a href="https://huggingface.co/Qwen/Qwen4-35B-A3B">Qwen / Qwen 4 - 35 B-A 3 B · Hugging Face</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#language models`, `#hardware optimization`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储官员警告通胀恶化并暗示将进一步加息](https://www.cnbc.com/2026/12/11/chicago-fed-president-goolsbee-worries-that-inflation-is-getting-worse.html) ⭐️ 9.0/10

芝加哥联邦储备银行行长古尔斯比与美联储理事沃勒表示，由于服务业和电子产品等关键领域的通胀形势正在恶化，美联储预计将在 2027 年再加息两到三次。

rss · CNBC Finance · 12月11日 19:52

**「背景」** 此前在 2026 年 12 月，联邦公开市场委员会（FOMC，即负责制定美国利率政策的委员会）一致投票决定将基准利率上调 0.25 个百分点，达到 4%-4.25%的目标区间。

**「影响」** 持续的加息预期推高了市场对未来借贷成本上升的定价，金融市场预计 1 月会议再次加息的概率约为 73.5%。

**标签**: `#Federal Reserve`, `#Inflation`, `#Interest Rates`, `#Monetary Policy`, `#Economy`

---

<a id="item-finance-news-2"></a>
### [中美人工智能竞争最新动态](https://www.cnbc.com/2026/12/10/china-us-ai-race-costs.html) ⭐️ 7.0/10

根据咨询机构荣鼎集团周四发布的报告，美国人工智能模型在性能和成本排名上重新占据领先地位，此前中国实验室凭借“开源、廉价且足够好”所建立的优势正在减弱。

rss · CNBC Finance · 12月11日 01:35

**「背景」** 近期美国对英伟达（Nvidia）对华芯片销售实施的新规则和审查，进一步限制了中国企业获取用于训练新 AI 模型的先进半导体，而美国企业则利用充足的算力降低了运营成本。

**「影响」** 面对成本与性能优势的缩小，中国人工智能企业正通过推出腾讯 WorkBuddy 和字节跳动飞书等面向政府和金融等行业的企业级工具来吸引用户。

**标签**: `#Artificial Intelligence`, `#Technology Competition`, `#Semiconductors`, `#U.S.-China Relations`, `#Enterprise Software`

---

<a id="item-finance-news-3"></a>
### [香港转数快将接入银联二维码支付](https://global.hk01.com/%E8%B4%A2%E7%BB%8F%E5%BF%AB%E8%AE%AF/60420447/) ⭐️ 7.0/10

香港金管局与银联国际宣布，香港的“转数快”支付系统将于 12 月 14 日起接入银联二维码支付服务，首阶段有 9 家机构参与，未来将覆盖全球 40 多个地区逾 1 亿商户。

telegram · zaihuapd · 12月11日 05:12

**「背景」** “转数快”是香港推出的即时支付平台，此次接入银联网络旨在进一步拓展其在内及海外等地区的跨境消费支付场景。

**「影响」** 香港市民未来使用参与该服务的手机银行或电子钱包时，将可在更广泛的境内外商户通过扫描银联二维码进行即时支付。

**标签**: `#Cross-Border Payments`, `#Hong Kong Financial Markets`, `#UnionPay`, `#Financial Technology`, `#Monetary Policy`

---