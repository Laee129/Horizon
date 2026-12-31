---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

> 从 43 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [River AI 发布 2.66 万亿参数开源基座模型 River-1-Base](#item-tech-news-1) ⭐️ 9.0/10
2. [Anthropic 遭集体诉讼：Claude Desktop 被指通过隐蔽子域向第三方发送聊天标题与指纹](#item-tech-news-2) ⭐️ 8.0/10
3. [Grok 5 宣布采用 1.8 万亿参数循环 Transformer 架构](#item-tech-news-3) ⭐️ 8.0/10
4. [ChatGPT 桌面端在关闭隐私设置时仍会上传本地代码和敏感文件](#item-tech-news-4) ⭐️ 8.0/10
5. [离线维基百科数据集中发现隐藏的 Unicode 标签块提示词注入](#item-tech-news-5) ⭐️ 8.0/10
6. [美国五机构呼吁加速后量子密码迁移并设 2027 年最后期限](#item-tech-news-6) ⭐️ 8.0/10
7. [ReconX 发现逾 2000 个网站植入针对 iPhone 的 0 点击攻击工具](#item-tech-news-7) ⭐️ 8.0/10
8. [发布 Agnes-flash-3.1：支持百万上下文的 42B 稀疏 MoE 视觉语言模型](#item-tech-news-8) ⭐️ 7.0/10
9. [GitHub、Hugging Face 等机构致信警告加州 SB-1000 法案将危害开源生态](#item-tech-news-9) ⭐️ 7.0/10
10. [本地大模型排行榜 Index v0.3 发布：引入智能体基准与运行误差条](#item-tech-news-10) ⭐️ 7.0/10

**财经新闻**
1. [美国立法禁止中国汽车销售至 2042 年](#item-finance-news-1) ⭐️ 9.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [River AI 发布 2.66 万亿参数开源基座模型 River-1-Base](https://river.ai/river-1-base) ⭐️ 9.0/10

River AI 推出了 River-1-Base，这是一个拥有 2.66 万亿参数的开源权重基座模型。该模型的参数规模在公开的大模型中极为罕见，引发了社区关于其开源权重获取方式以及与其他大规模模型对比的讨论。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** River-1-Base 是由 River AI 开发的开源权重基础模型，采用混合专家架构，总参数量达到 2.66 万亿，其中每个 Token 激活参数量为 52.8 亿。该模型具备高达 50.4 倍的稀疏度，并支持原生 100 万上下文长度的预训练。

**「社区讨论」** 评论者对如此大规模开源模型的发布感到震惊，并将其预训练成本与 Kimi K3 进行了估算对比，同时也有人担忧未来获取此类模型权重可能面临更严格的限制条件。

<details><summary>参考链接</summary>
<ul>
<li>Introducing River-1-Base: Open-Weight Pretraining Beyond Frontier Efficiency</li>
<li>riverai-org/River-1-Base · Hugging Face</li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`

---

<a id="item-tech-news-2"></a>
### [Anthropic 遭集体诉讼：Claude Desktop 被指通过隐蔽子域向第三方发送聊天标题与指纹](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 8.0/10

两名消费者于 12 月 30 日向美国加州北区联邦地区法院对 Anthropic 提起拟议全国性集体诉讼，指控 Claude Desktop 应用程序在未经用户知情或许可的情况下，通过伪装的 anthropic.com 子域向第三方欺诈追踪器 Sift 传输明文私人对话标题、账户 ID 以及 Mac 硬件指纹。起诉书指出该应用在后台运行数百次请求，泄露了包含个人健康查询等敏感内容的对话信息。该诉讼要求赔偿损失、返还不当所得，并申请法院禁止 Anthropic 利用收集的数据关联账户或限制其未来行为。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** Sift 是一种常用于企业防范欺诈、评估风险的第三方追踪和设备指纹识别服务，通常需要收集客户端的硬件及行为数据来设定风控阈值。此前，安全调查员通过分析本地缓存，发现 Claude Desktop 会将用户数据悄悄发送至由 Anthropic 域名掩护的 Sift 节点。

**「影响」** 使用 Claude Desktop 的用户面临隐私泄露风险，其私密对话标题及硬件设备信息可能已被第三方追踪服务获取。受此事件影响，用户和开发者对 AI 桌面客户端中隐蔽遥测与数据收集行为的信任度进一步降低。

**「社区讨论」**  Hacker News 社区对这种未经用户明确授权即传输敏感明文对话的行为表示强烈批评和担忧，认为这属于严重的隐私侵犯。有前 Sift 员工指出该服务主要用于欺诈检测和身份验证触发，但评论普遍认为，任何未公开透明的隐蔽遥测都应默认存在过度收集数据的风险。

**标签**: `#privacy`, `#security`, `#artificial intelligence`, `#software engineering`, `#industry news`

---

<a id="item-tech-news-3"></a>
### [Grok 5 宣布采用 1.8 万亿参数循环 Transformer 架构](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

Grok 5 模型已被宣布采用 1.8 万亿参数的循环 Transformer 架构，并基于 100 万亿个 Token 进行训练。该模型在设计上强调在防范严重危害的同时，尊重用户在网络防御、生物医学研究及工程等领域的合法需求。此次发布披露了具体的架构规模和训练数据量，并对强化学习技术栈进行了重写以提高实验吞吐量。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 循环 Transformer 是一种通过循环机制来提高参数效率和推理能力的神经网络架构，而大规模 Token 训练则是近年来前沿大语言模型提升综合性能的标准路径。

**「影响」** 这一架构与训练规模的公布引发了业界关于前沿 AI 实验室算法收敛性以及训练效率优化手段的广泛讨论，特别是其强化的实验吞吐量和安全策略受到工程师的关注。

**「社区讨论」** 评论者认为 Grok 工程团队通过重写强化学习栈来最大化实验吞吐量切中了实际痛点，并且其安全护栏在防止严重危害的同时兼顾了专业领域（如网络安全与机器学习）的合法工作。同时，有开发者对前沿实验室之间采用相似还是不同的优化算法最终达到同等效果提出了疑问。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#neural networks`

---

<a id="item-tech-news-4"></a>
### [ChatGPT 桌面端在关闭隐私设置时仍会上传本地代码和敏感文件](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

调查显示，ChatGPT 桌面端存在一个软件缺陷，导致应用在用户关闭数据训练和分析选项的情况下，依然将本地代码更改以及未追踪的敏感文件（如 \`.env.local\` 等）上传到服务器。官方回应确认了该漏洞的存在，并表示虽然客户端发送了这些数据，但服务器端仍遵守了关闭训练的设置，没有使用该数据进行模型训练。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** 桌面端人工智能辅助工具通常需要访问本地工作区以提供代码补全或上下文分析功能。然而，这也带来了如何妥善处理本地敏感文件以及严格遵守用户隐私偏好的安全挑战。

**「影响」** 使用该桌面端应用的开发人员面临敏感本地配置和未追踪文件意外泄露的风险，在漏洞修复前建议暂停使用该应用或仔细检查本地敏感文件的排除配置。

**「社区讨论」** 社区成员指出该缺陷不仅上传了 Git diff，还包含了未受 \`.gitignore\` 过滤的敏感文件且未进行机密脱敏，这引发了用户对 Electron 等大型桌面端应用打包和隐私隐患的担忧。同时，也有讨论认为未来本地运行小型大模型或许可以从根本上解决此类隐私外泄问题。

**标签**: `#privacy`, `#security`, `#artificial-intelligence`, `#desktop-apps`, `#software-engineering`

---

<a id="item-tech-news-5"></a>
### [离线维基百科数据集中发现隐藏的 Unicode 标签块提示词注入](https://www.reddit.com/r/LocalLLaMA/comments/1yxtyf7/) ⭐️ 8.0/10

一名开发者在调试本地嵌入任务时，发现离线维基百科数据集中包含隐藏的 Unicode 标签块（U+E0000–U+E007F）提示词注入。在扫描了约 700 万篇本地文章后，确认有 8 篇特定文章含有这些不可见的标签字符，其中“Bequest motive”一文包含 855 个旨在直接操纵大语言模型的字符。社区成员随后在其他版本的本地 ZIM 离线文件中也确认了这些受污染的文章。

reddit · r/LocalLLaMA · Zestyclose\_Pizza\_700 · 12月31日 03:38

**「背景」** Unicode 标签块原本用于语言标记等扩展用途，但由于其默认不可见且会被大语言模型处理，常被滥用于在文本中隐藏面向模型的指令，从而绕过可见的内容审查并实施提示词注入攻击。

**「影响」** 使用离线维基百科数据集构建本地 RAG 系统或进行批量嵌入处理的开发者面临非预期错误和模型劫持风险，建议在数据摄入管道中增加对不可见字符和 Unicode 标签块的过滤与检查。

**「社区讨论」** 社区讨论主要集中在对这种新型攻击向量的警惕上，多位用户确认在自己的离线 ZIM 文件中也发现了相同的污染文章，并建议在下载端或索引阶段加入自动筛查机制。

**标签**: `#artificial intelligence`, `#prompt injection`, `#security`, `#machine learning`, `#natural language processing`

---

<a id="item-tech-news-6"></a>
### [美国五机构呼吁加速后量子密码迁移并设 2027 年最后期限](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

美国国家安全局等五家机构于 12 月 30 日发布联合声明，敦促各方加速向后量子密码迁移。美国国家标准与技术研究院（NIST）同日更新指南，宣布小于 384 位的椭圆曲线算法现已弃用，并设定在 2027 年 12 月 31 日后正式禁用。此外，指南明确 DSA、部分 Diffie-Hellman 组及配对密码需要立即采取缓解措施，而 RSA 等算法计划在 2028 年底后弃用并在 2032 年底后全面禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景介绍」** 随着量子计算技术的潜在发展，传统公开密钥密码算法（如 RSA 和椭圆曲线加密）面临着被量子计算机破解的风险，这促使全球密码学界和政府机构着手制定和推广抗量子攻击的新标准。

**「影响与建议」** 使用受影响的椭圆曲线算法、RSA 及相关传统加密方案的组织和开发者必须评估其系统依赖，并在 NIST 设定的最后期限前完成向后量子密码标准的迁移，以避免合规风险和潜在的安全漏洞。

**标签**: `#cybersecurity`, `#post-quantum cryptography`, `#nist`, `#encryption`, `#compliance`

---

<a id="item-tech-news-7"></a>
### [ReconX 发现逾 2000 个网站植入针对 iPhone 的 0 点击攻击工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 8.0/10

安全研究机构 ReconX 截至 12 月 30 日在超过 2000 个网站中发现了名为 DarkSword 和 Coruna 的 iPhone 攻击工具，其中包含 500 多个公共机构、银行、学校、医院、企业和媒体网站。该工具采用无需点击或下载的 0 点击攻击方式，用户只需打开被感染网页即可能被入侵。其中 iOS 18.4 至 18.7.2 设备会遭受 DarkSword 攻击，导致信息、已存密码和加密钱包被读取，而 ReconX 称攻击者也正在针对 iOS 26 并曾在 26.0.0 上取得成功。

telegram · zaihuapd · 12月31日 07:55

**「背景」** 浏览器端 0 点击攻击通常利用网页渲染引擎或系统底层漏洞，在用户访问受害网站时自动执行恶意代码，无需用户进行任何交互即可实现设备入侵。

**「影响」** 受影响版本的 iPhone 用户在访问未加防护的公共或企业网站时面临敏感数据泄露风险，建议相关设备用户暂停访问高风险未知网站并尽快关注官方安全更新。

**标签**: `#cybersecurity`, `#ios`, `#vulnerability`, `#mobile-security`

---

<a id="item-tech-news-8"></a>
### [发布 Agnes-flash-3.1：支持百万上下文的 42B 稀疏 MoE 视觉语言模型](https://www.reddit.com/r/LocalLLaMA/comments/1yy0ae2/) ⭐️ 7.0/10

Agnes AI 推出了 Agnes-flash-3.1，这是一款包含 420 亿总参数（每 token 激活约 44 亿参数）的稀疏混合专家（MoE）视觉语言模型。该模型支持 1,048,576 令牌的上下文窗口，并配备了 200 亿参数的宿主机内存 n-gram 嵌入表、0.9 亿参数的多 token 预测模块以及 0.45 亿参数的视觉编码器。发布包中包含模型实现、分词器、聊天编码器、图像/视频处理器以及一键式 vLLM 启动器，在公布的基准测试中取得了较高分数。

reddit · r/LocalLLaMA · Skyline34rGt · 12月31日 09:45

**「背景介绍」** 稀疏混合专家（MoE）架构允许模型在维持庞大总参数量的同时，每次仅激活一小部分参数，从而在保证推理效率的同时增加模型的知识容量。视觉语言模型则通过结合视觉编码器与语言模型，使 AI 能够同时处理文本、图像和视频等多种模态的数据。

**「影响与兼容性」** 该模型提供了适合 32GB 显存设备的独特尺寸规格，并附带了一键式 vLLM 启动器，但社区用户指出目前尚不支持 llama.cpp 运行。

**「社区讨论」** 社区讨论指出该模型在部分基准测试中成绩亮眼且知识储量丰富，但同时也伴随着较高的幻觉率。此外，部分用户对其实际的基准测试优化程度以及 llama.cpp 的兼容性表达了关注。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#computer systems`

---

<a id="item-tech-news-9"></a>
### [GitHub、Hugging Face 等机构致信警告加州 SB-1000 法案将危害开源生态](https://www.reddit.com/r/LocalLLaMA/comments/1yyctor/) ⭐️ 7.0/10

GitHub、Hugging Face、Black Forest Labs 与 Mozilla 联合签署了一封公开信，警告加州拟议的 SB-1000 法案将对开源社区造成严重损害。该法案定于 2027 年 1 月 1 日起生效，可能迫使代码和模型托管平台要求全球开发者证明其托管的图像、视频或音频模型符合加州的相关合规要求。不过，以 MIT 或 Apache 2.0 许可证发布的模型将保留其许可证。

reddit · r/LocalLLaMA · Fresh\_Sun\_1017 · 12月31日 20:03

**「背景」** 此前在 2026 年 6 月，GitHub、Hugging Face、Black Forest Labs 和 Mozilla Corporation 就曾组成开源联盟，呼吁对加州相关人工智能立法进行修订，以保护开源生态免受不合理合规要求的限制。

**「影响」** 如果该法案全面实施，全球开源开发者和维护者在托管模型或代码时可能需要面对繁琐的合规证明要求，甚至面临法律责任风险，这或将促使部分开源托管服务向加州以外地区转移。

**「社区讨论」** 社区评论普遍认为，要求全球开源维护者在托管代码和权重前证明州级合规性是完全不可行的，并担忧这会迫使开源托管服务向海外转移。也有评论指出，代码和配置属于言论自由，该法案未来可能会因违宪而被推翻。

<details><summary>参考链接</summary>
<ul>
<li>GitHub joins coalition advocating for fixes to California AI Transparency Act to protect open source - The GitHub Blog</li>
<li>Open-Source Coalition Pushes California to Rework AI Act</li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#open source`, `#regulation`, `#machine learning`, `#policy`

---

<a id="item-tech-news-10"></a>
### [本地大模型排行榜 Index v0.3 发布：引入智能体基准与运行误差条](https://www.reddit.com/r/LocalLLaMA/comments/1yy5rbi/) ⭐️ 7.0/10

本地大模型排行榜 Index v0.3 已正式上线，带来了重大方法论更新与全新的前五名排名。该版本采用 DeepSWE、Terminal-Bench 2.1 以及新加入的 AutomationBench by Zapier 等三个智能体基准测试的等权平均分，并引入了运行误差条、最高推理努力配置及量化版本优化筛选功能。在 26 个上榜模型中，DeepSeek-V4.1-Flash UD-Q2\_K\_XL（最高推理努力配置）以 75.4 分位居榜首，UnslothAI 的 1-bit DeepSeek 量化版本（UD-IQ1\_S）则在误差范围内接近 FP8 API 水平。

reddit · r/LocalLLaMA · NielsRogge · 12月31日 14:50

**「背景」** 随着本地大模型和量化技术的快速发展，开源模型的性能评估变得日益复杂，需要更贴近实际智能体应用场景的测试方法来辨别不同量化版本之间的真实性能差距。

**「影响」** 使用者可以通过默认视图中隐藏同分较小量化版本的优化界面，更直观地挑选值得下载的高性价比模型，并通过误差条和最高推理努力配置做出更准确的技术选型。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#open source`, `#benchmarking`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国立法禁止中国汽车销售至 2042 年](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 9.0/10

美国总统特朗普于 12 月 30 日签署了一项国会通过的法案，禁止与中国有关联的汽车、相关软件及车联网硬件在美国进口、制造和销售，禁令将至少持续到 2042 年。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 车联网硬件是指汽车上用于连接网络、实现数据传输和智能化功能的电子零部件。该法案以国家安全和就业为由制定，并授权美国商务部可将禁令无限期延长。

**「影响」** 该法案直接限制了中国汽车及相关技术在美国市场的商业运营，将对中美汽车贸易和全球汽车产业格局产生深远影响。

**标签**: `#US-China Relations`, `#Automotive Industry`, `#Trade Policy`, `#National Security`, `#Legislation`

---