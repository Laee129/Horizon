---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

> 从 51 条内容中筛选出 17 条重要资讯。

---

**科技新闻**
1. [Anthropic 在 Claude 桌面版中集成未公开设备扫描模块并引发信任危机](#item-tech-news-1) ⭐️ 9.0/10
2. [OpenSSH 10.7 发布，引入后量子密码学准备与大量修复](#item-tech-news-2) ⭐️ 9.0/10
3. [Ansible 官方注册表 Ansible Galaxy 遭遇重大安全漏洞](#item-tech-news-3) ⭐️ 9.0/10
4. [FastAPI 引入由 FastMCP 驱动的 MCP 原生支持](#item-tech-news-4) ⭐️ 8.0/10
5. [研究人员探讨破解 SpaceX 星链用户终端的技术与漏洞](#item-tech-news-5) ⭐️ 8.0/10
6. [特朗普拒绝签署但不行使否决权，《2026 年出口管制现代化法案》将于 1 月 1 日自动生效](#item-tech-news-6) ⭐️ 8.0/10
7. [中国首部人工智能法草案提请全国人大常委会初次审议](#item-tech-news-7) ⭐️ 8.0/10
8. [Cacti 存在严重漏洞，特定 Nginx 配置下可免登录创建管理员账户](#item-tech-news-8) ⭐️ 8.0/10
9. [深度学习工程师心境与开源 AI 的社区讨论](#item-tech-news-9) ⭐️ 7.0/10
10. [Linux 内核提出为文件描述符引入安全封印机制](#item-tech-news-10) ⭐️ 7.0/10
11. [Unsloth 发布 Qwen4-35B-A3B 的 Dynamic v3.5 GGUF 量化版本](#item-tech-news-11) ⭐️ 7.0/10
12. [本地大模型实践者热议 FP4 权重发布趋势的局限与挑战](#item-tech-news-12) ⭐️ 7.0/10
13. [无需嵌入器的新型检索增强生成技术：大模型内部状态可作检索索引](#item-tech-news-13) ⭐️ 7.0/10
14. [宇树开源 Dex5-S 灵巧手转笔与视觉遥操作技能](#item-tech-news-14) ⭐️ 7.0/10

**科技博客**
1. [From Vendor Forks to Native Plugins: Inside vLLM Ascend&\#x27;s Plugin Architecture and Evolution](#item-tech-blog-1) ⭐️ 9.0/10
2. [MAGI-2 日构建支持：在 vLLM-Omni 上运行 482B 混合专家扩散模型](#item-tech-blog-2) ⭐️ 8.0/10

**财经新闻**
1. [特朗普批评美联储为美国最大敌人并施压降息](#item-finance-news-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anthropic 在 Claude 桌面版中集成未公开设备扫描模块并引发信任危机](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 9.0/10

Anthropic 在 Claude Desktop 中内置了一个名为 Umber Finch 的加密设备检查模块，该模块在离线测试中执行了大量系统查询并收集硬件身份识别信息。在引发开发者社区的强烈反感与安全担忧后，Anthropic 承认了该测试的存在并予以关闭，同时解释称此举旨在识别违规的账号农场与权限转售行为，且未读取聊天内容。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 随着大模型客户端（如 Claude Desktop 及命令行工具 Claude Code）在日常开发中的广泛应用，其对本地系统的访问权限以及内置功能逐渐成为用户与安全研究人员密切监控的焦点。

**「影响」** 此次事件严重损害了用户对 Anthropic 的信任，许多开发者开始质疑闭源 AI 桌面客户端的安全性，并转向使用本地运行的开源大模型或加强对客户端流量的审查。

**「社区讨论」** 社区讨论集中批评了 Anthropic 采用加密二进制文件隐蔽运行的行为，评论指出无论其初衷是否为防范滥用，这种不透明的做法均构成了对用户信任的背叛。

**标签**: `#artificial intelligence`, `#computer security`, `#software engineering`, `#industry news`, `#privacy`

---

<a id="item-tech-news-2"></a>
### [OpenSSH 10.7 发布，引入后量子密码学准备与大量修复](https://www.openssh.org/releasenotes.html) ⭐️ 9.0/10

OpenSSH 10.7 已正式发布，带来了该项目历史上数量空前的错误修复，其中包括部分具有安全影响的修复。该版本标志着 OpenSSH 项目针对经典密码学（特别是有限域密码学和 256 位素数字段上的椭圆曲线密码学）日益增长的不确定性，迈出了应对后量子密码学的第一步。新版本专注于尽快推动向后量子密码学的过渡，在无法立即过渡时优先采用具有更高安全裕度的临时经典算法，并加速淘汰安全裕度较低的经典算法。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 是连接远程系统最常用的安全外壳协议实现，长期以来依赖传统的有限域和椭圆曲线等经典密码学算法来保障通信安全。随着后量子计算时代的临近，学术界与密码学界对传统加密算法可能受到的潜在威胁日益关注，促使基础加密软件着手评估并引入抗量子攻击的新算法。

**「影响」** 由于该版本涉及向后量子密码学的过渡以及对经典算法的加速弃用，系统管理员和开发者在升级时需要评估客户端和服务器端的算法兼容性。同时，由于双方均需升级以适配新密码学策略，升级过程可能需要一定时间来完成广泛的生态系统传播。

**「社区讨论」** 社区讨论普遍关注后量子密码学的过渡进展，并探讨了在远程连接层移除压缩机制、加速弃用老旧算法以及安全补丁在各 Linux 发行版中的分发周期等实际运维问题。

**标签**: `#openssh`, `#security`, `#cryptography`, `#networking`, `#software release`

---

<a id="item-tech-news-3"></a>
### [Ansible 官方注册表 Ansible Galaxy 遭遇重大安全漏洞](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 9.0/10

Ansible 官方自动化内容注册表 Ansible Galaxy 发生重大安全入侵事件。自 12 月 7 日攻击发生以来，所有通过直接下载、镜像或缓存获取相关集合的用户和组织均受到影响，需要对系统中的集合与角色完整性进行核查。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是官方且广泛使用的自动化内容分发与管理注册表，供开发者下载和共享 Ansible 集合与角色。

**「影响与建议」** 自 12 月 7 日起下载过 Ansible Galaxy 集合的组织和开发者面临供应链安全风险，建议尽快核查系统内已安装的集合、版本、路径、来源及安装日期，以确认是否受到该漏洞影响。

**「社区讨论」** 社区讨论指出软件包管理器存储库目前面临极高风险，有用户在 Ansible 论坛分享了如何检查系统上安装的集合、版本、来源及安装日期的具体排查方法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible’s Official Registry | LAVA</a></li>

</ul>
</details>

**标签**: `#security`, `#ansible`, `#supply-chain`, `#infrastructure`

---

<a id="item-tech-news-4"></a>
### [FastAPI 引入由 FastMCP 驱动的 MCP 原生支持](https://fastapi.tiangolo.com/tutorial/mcp/) ⭐️ 8.0/10

FastAPI 现已原生支持模型上下文协议（MCP），该功能由 FastMCP 驱动，旨在实现网络 API 与 AI 代理之间的无缝集成。此更新将 FastMCP 依赖项打包整合进 FastAPI 中，供现有的 FastAPI 与 FastMCP 用户直接使用，但具体版本控制由 FastAPI 统一接管。

hackernews · tiangolo · 12月28日 12:43 · [社区讨论](https://news.ycombinator.com/item?id=51086720)

**「背景」** 模型上下文协议（MCP）是一种用于连接大语言模型客户端与后端数据源及工具的服务器协议。此前，开发者需要手动配置外部工具来将 Web 框架与 AI 代理标准进行对接。

**「影响」** 使用该集成的开发者需要注意安全风险，因为标准的 FastAPI 依赖项（如身份验证）可能无法自动应用到 MCP 工具中，从而可能导致安全漏洞。

**「社区讨论」** 评论者指出全局 FastAPI 依赖项无法直接应用于 MCP 工具，这可能会引发安全隐患，并建议在代理交互中使用短期凭据来缩减攻击面。

**标签**: `#FastAPI`, `#MCP`, `#Artificial Intelligence`, `#Software Engineering`, `#APIs`

---

<a id="item-tech-news-5"></a>
### [研究人员探讨破解 SpaceX 星链用户终端的技术与漏洞](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 8.0/10

一场安全会议演讲探讨了针对 SpaceX 星链用户终端的逆向工程与硬件破解技术。演讲展示了相关的安全研究成果，并指出厂商在收到报告的同一天便迅速修复了相关漏洞。这一快速响应凸显了硬件及网络系统中漏洞披露与修复的高效流程。

hackernews · ersinesen · 12月28日 13:07 · [社区讨论](https://news.ycombinator.com/item?id=51086990)

**「背景」** 星链（Starlink）是由 SpaceX 运营的卫星互联网星座，其用户终端涉及复杂的软硬件协同与专有网络协议。对这类卫星终端进行安全研究通常需要结合硬件逆向工程、嵌入式系统分析以及底层网络协议栈调试。

**「影响」** 由于 SpaceX 在漏洞报告当日便完成了修复并推进了后续加固，使用户终端的安全性得到了即时提升，同时也为物联网和硬件厂商处理漏洞响应树立了高效的标杆。

**「社区讨论」** 社区评论指出，SpaceX 在收到报告的同一天便修复了 TFTP 守护进程中的漏洞，并向研究人员支付了 10 万美元奖金，随后邀请他们前往总部协助使用 PAC、MDWE 和 seccomp 进一步加固系统栈。评论者认为这种响应速度在物联网和路由器行业中极为罕见。

**标签**: `#security`, `#hardware`, `#networking`, `#satellite`, `#reverse-engineering`

---

<a id="item-tech-news-6"></a>
### [特朗普拒绝签署但不行使否决权，《2026 年出口管制现代化法案》将于 1 月 1 日自动生效](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

美国总统特朗普虽然认为《2026 年出口管制现代化法案》对美中关系和国家安全有害并拒绝签署，但他也选择不予否决，致使该法案将于 2027 年 1 月 1 日自动生效。新法案将此前主要依赖商务部行政规则的对华芯片限制升级为联邦法律，不仅明确禁止英伟达 Blackwell 等顶级 AI 芯片对华出口，还通过了封堵远程算力租赁、限制代工产能、绑定盟友设备维护、将 AI 模型蒸馏纳入打击范围等多项全链条监管措施。

telegram · zaihuapd · 12月28日 01:01

**「背景介绍」** 在此之前，美国对华半导体及相关技术的出口管制主要由商务部通过行政规章进行管理，行政部门在设定芯片性能门槛和发放豁免许可方面拥有较大的自由裁量权。

**「影响与兼容性」** 随着法案正式生效，未来若要放松相关管制必须经过国会修法，行政部门将难以单方面放行。同时，相关企业需在云端算力租赁、供应链出货比例、盟友设备维护及违规处罚等方面全面适应更严苛的联邦法律合规要求。

**标签**: `#semiconductors`, `#artificial intelligence`, `#export controls`, `#hardware`, `#technology policy`

---

<a id="item-tech-news-7"></a>
### [中国首部人工智能法草案提请全国人大常委会初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

《中华人民共和国人工智能法（草案）》于 12 月 28 日提请十四届全国人大常委会第二十六次会议进行初次审议。该草案共计 6 章 81 条，从人工智能的发展、治理与国际合作等维度做出明确规定，并为各行业的应用发展预留了相应的制度空间。草案强调统筹发展与安全，要求建立人工智能协调机制及覆盖全生命周期的安全风险防治体系，同时确立了分级分类治理机制、动态适应的监管体系以及针对违法违规行为的法律责任。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 在此之前，中国针对生成式人工智能及算法推荐等特定技术领域出台过相关部门规章和专项行政法规，但尚无统一的、涵盖整个人工智能产业发展的国家级专门法律。此次提请审议的人工智能法草案旨在从国家立法层面确立基础性的监管和治理框架。

**「影响」** 相关技术企业和行业开发者未来需密切关注该法的立法进展与最终条文，并根据分级分类治理及全生命周期安全监管的要求，提前评估和调整其人工智能产品与服务的合规体系。

**标签**: `#artificial intelligence`, `#ai regulation`, `#policy`, `#china`, `#legal`

---

<a id="item-tech-news-8"></a>
### [Cacti 存在严重漏洞，特定 Nginx 配置下可免登录创建管理员账户](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

网络监控工具 Cacti 被曝出一个严重漏洞，受影响版本为 1.2.0 至 1.2.31，其 CVSS 评分高达 9.8。当 Nginx 未先检查文件是否存在便将请求交由 PHP-FPM 处理时，攻击者可利用该漏洞在无需登录的情况下创建永久管理员账户。目前官方尚未发布修复版本，且概念验证代码已公开，但暂无确认的攻击事件，该漏洞以 GHSA-qpc4-4j9q-wc9g 进行跟踪。

telegram · zaihuapd · 12月28日 13:57

**「背景」** Cacti 是一个广泛使用的开源网络监控和图表绘制工具，通常与 Web 服务器和 PHP 运行环境配合部署。当 Web 服务器对静态与动态请求的分发配置存在缺陷时，往往会导致未授权的文件访问或脚本执行风险。

**「影响与建议」** 由于尚无官方补丁且概念验证代码已公开，系统管理员应立即采取缓解措施，包括限制访问、修改 Nginx 配置以为 PHP 位置添加文件存在检查、设置 cgi.fix\_pathinfo=0，并仔细审查现有账户与 SNMP 字符串。

**标签**: `#security`, `#vulnerability`, `#cacti`, `#nginx`, `#php-fpm`

---

<a id="item-tech-news-9"></a>
### [深度学习工程师心境与开源 AI 的社区讨论](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer) ⭐️ 7.0/10

一篇针对 DeepSeek 工程师心境与人工智能发展轨迹的分析文章引起了社区关注。讨论主要围绕开源模型的未来走向以及从业者的真实心态展开。评论区对文章中关于黄金时代的翻译进行了更正，并探讨了开源 AI 对减少大型数据中心依赖的潜在作用。

hackernews · airhangerf15 · 12月28日 19:51 · [社区讨论](https://news.ycombinator.com/item?id=51093131)

**「背景」** 随着 DeepSeek 等前沿 AI 模型在性能和成本效率上的突破，其研发团队的工程文化和技术路径受到了行业内外的持续关注。

**「影响」** 读者和开发者从中得以一窥头部 AI 团队的内部视角，进而对开源人工智能模型能否在未来降低对大型数据中心的依赖展开了讨论。

**「社区讨论」** 评论者 Xunjin 认为开源模型需要成功普及以减少对大企业数据中心的依赖，而 dwohnitmok 指出原文中关于黄金时代的表述带有“错觉”之意，翻译应当更为悲观和现实。

**标签**: `#artificial intelligence`, `#machine learning`, `#deepseek`, `#industry analysis`, `#software engineering`

---

<a id="item-tech-news-10"></a>
### [Linux 内核提出为文件描述符引入安全封印机制](https://lwn.net/Articles/1114754/) ⭐️ 7.0/10

Linux 开发者 Josef Bacik 提出了一项新的内核机制，允许进程为文件 descriptor（文件描述符）附加安全“封印”。该机制旨在限制接收进程对跨进程传递的文件描述符执行诸如重新打开、ioctl 调用或重绑定套接字等未授权操作。这项提议增强了 Linux 系统中的进程隔离与能力控制能力。

rss · LWN.net · 12月28日 16:15

**「背景」** 传统上，拥有文件描述符的进程可以根据文件的打开方式进行读写，甚至能执行更广泛的系统操作。当进程间传递文件描述符时，创建者往往无法完全信任接收者仅使用特定的受控功能。

**「影响」** 采用该机制后，系统开发者和特权进程在跨进程传递文件描述符时能够实施更细粒度的权限控制，从而降低接收方滥用权限的安全风险。

**标签**: `#Linux kernel`, `#Security`, `#Operating Systems`, `#Systems Programming`

---

<a id="item-tech-news-11"></a>
### [Unsloth 发布 Qwen4-35B-A3B 的 Dynamic v3.5 GGUF 量化版本](https://www.reddit.com/r/LocalLLaMA/comments/1yvptcd/) ⭐️ 7.0/10

Unsloth 推出了基于全新 Dynamic v3.5（UD3.5）算法的 Qwen4-35B-A3B GGUF 量化版本。该版本采用基于代理编码、多语言对话和结构化 JSON 等任务训练出的全新 imatrix，官方称其在 Terminal Bench 4.1 等代理基准测试中得分最高，并能比其他量化版本恢复更多 BF16 性能。此外，UD3.5 量化版本在保持更高准确率的同时，推理长度减少了 10% 至 20%，其思考长度也最接近原始 FP8 基准。

reddit · r/LocalLLaMA · danielhanchen · 12月28日 16:24

**「背景介绍」** GGUF 是一种常用于在本地硬件上高效运行大型语言模型的量化文件格式。量化过程通常需要通过重要性矩阵（imatrix）来确定不同权重对模型性能的影响程度，从而在压缩模型体积的同时尽可能保留原始精度。

**「社区讨论」** 社区用户对该量化版本表现出浓厚兴趣，并询问了有关循环版本、多语言问题以及对其他模型（如 Mistral 5 Nano）支持的计划。同时，也有用户讨论了使用高度偏向代理任务的 imatrix 是否会隐式改变模型在创意写作等其他场景下的默认行为。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#quantization`, `#llm`

---

<a id="item-tech-news-12"></a>
### [本地大模型实践者热议 FP4 权重发布趋势的局限与挑战](https://www.reddit.com/r/LocalLLaMA/comments/1yvnbz7/) ⭐️ 7.0/10

针对近期大模型社区频频直接发布 FP4 格式权重的趋势，本地推理实践者指出其在缺乏原生 FP4 硬件支持的设备上带来了显著痛点。由于 FP4 权重无法干净地转换为 INT4，二次量化会引入约 7.4% 的相对均方根误差（RMS），迫使用户在承受累积精度损失或改用高开销的 FP16 之间做出选择。

reddit · r/LocalLLaMA · SpyderJack · 12月28日 14:43

**「背景」** 随着 Blackwell 等新一代硬件架构的普及，各大实验室开始针对具备原生低精度加速能力的平台发布 FP4 权重。然而，对于使用老旧加速卡或消费级 GPU 等缺乏原生 FP4 硬件支持的设备的用户而言，处理这类权重往往需要依赖运行时反量化或额外的格式转换。

**「社区讨论」** 社区评论指出，FP4 格式对没有原生支持的硬件极其不友好，直接发布 FP4-only 权重而不提供高精度基底模型会迫使非前沿硬件用户承担转换开销与精度损失。不过也有观点认为，通过设计良好的内核或查找表将 FP4 直接反量化至 INT8/FP16，可以在一定程度上缓解这一问题。

**标签**: `#Machine Learning`, `#Quantization`, `#Hardware`, `#LLM Inference`, `#Open Source`

---

<a id="item-tech-news-13"></a>
### [无需嵌入器的新型检索增强生成技术：大模型内部状态可作检索索引](https://www.reddit.com/r/LocalLLaMA/comments/1yvmhjb/) ⭐️ 7.0/10

一项新技术允许利用大语言模型早中期内部的 Token 状态作为 RAG 索引，从而免除了对传统嵌入器的需求。通过在共享文本上拟合旋转，其他较小的模型也能够直接搜索该索引，相关论文与开源代码已在 GitHub 发布。

reddit · r/LocalLLaMA · bigattichouse · 12月28日 14:06

**「背景」** 传统的检索增强 generation（RAG）技术通常需要依赖独立的嵌入模型（Embedder）将文档和查询转化为向量以便进行相似度检索。

**「影响」** 该方法可能允许用户将大型模型的内部状态保留在内存中，供较小的模型直接调用和检索，从而改变模型的蒸馏与协作方式。

**「社区讨论」** 社区成员对该方法的实际应用场景（如模型蒸馏）表现出浓厚兴趣，并探讨了使用重排器（Reranker）以及对比不同模型宽度和训练质量对检索效果影响的可能性，同时也有用户指出当前说明文档相对晦涩。

**标签**: `#artificial intelligence`, `#machine learning`, `#retrieval-augmented generation`, `#language models`, `#open source`

---

<a id="item-tech-news-14"></a>
### [宇树开源 Dex5-S 灵巧手转笔与视觉遥操作技能](https://x.com/UnitreeRobotics/status/2137506962111955271) ⭐️ 7.0/10

宇树于 12 月 28 日在 X 宣布完全开源 Dex5-S 灵巧手的转笔和视觉遥操作两项技能，相关代码已托管至 GitHub 仓库。其中，视觉遥操作功能通过摄像头捕捉手部骨架，将动作实时映射至 22 自由度机器手，设备反馈延迟为 2 至 3 毫秒，并支持校准、暂停、录制和摄像头切换等操作。

telegram · zaihuapd · 12月28日 13:37

**「背景」** 灵巧手遥操作与精细化动态操作（如转笔）通常需要解决高自由度控制与低延迟视觉追踪的难题，开源相关软硬件控制技能有助于降低机器人研究和开发的门槛。

**「影响」** 研究人员和开发者能够直接获取并复现 Dex5-S 灵巧手的低延迟视觉遥操作与转笔控制代码，从而加速相关具身智能算法的测试与应用。

**标签**: `#robotics`, `#open source`, `#computer vision`, `#hardware`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [From Vendor Forks to Native Plugins: Inside vLLM Ascend&\#x27;s Plugin Architecture and Evolution](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin) ⭐️ 9.0/10

rss · vLLM Blog · 12月28日 00:00

**「背景」** 两年前启动 vLLM Ascend 项目时，开发团队的目标是让升腾 NPU 能够在 vLLM 中原生运行，同时避免维护落后的代码分支或在核心代码中散落繁琐的设备判断。随着时间推移，团队发现在外置插件（Out-of-Tree）模型下，如何平衡 Day-0 前沿模型快速接入与长期维护稳定性，成为了亟待解决的核心挑战。

**「方案」** 为了摆脱维护独立分支的负担，vLLM Ascend 演进出了一套深度集成核心各层的插件架构。在多进程运行时层面，NPUPlatform 和通用插件在启动时动态加载升腾运行时子系统，并通过统一的语义层屏蔽底层芯片差异。在算子与模型层，团队借助 @CustomOp.register\_oot、PluggableLayer 以及 Triton 调度器，将算子替换、复合层融合及非模块内核分发深入到框架各处，从而支持 FRACTAL\_NZ 权重布局与融合算子。在 KV 缓存管理上，插件引入了可插拔数据类型、异构规格描述符以及 AscendKVCacheConfigBuilder，实现了对复杂硬件页面的精细化编排。此外，通过可中断静态图封装（BreakableACLGraphWrapper）与双基线持续集成，该架构在确保原生体验的同时，大幅降低了跨版本升级的维护成本。

**「启示」** 作者总结认为，通过将特定硬件的生命周期钩子、深度算子替换和配置规划能力下沉至精心设计的插件接口中，异构加速后端完全可以在不牺牲上游版本迭代速度的前提下实现原生性能与 Day-0 支持。

**标签**: `#vLLM`, `#Plugin Architecture`, `#Hardware Acceleration`, `#Ascend NPU`, `#Model Serving`

---

<a id="item-tech-blog-2"></a>
### [MAGI-2 日构建支持：在 vLLM-Omni 上运行 482B 混合专家扩散模型](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 随着 Sand.ai 推出拥有 482B 参数的 MAGI-2 多模态扩散大模型，实现视频与立体声的联合生成带来了巨大的显存开销与计算挑战。现有的运行框架在面对这种超大规模的混合专家（MoE）扩散架构时，往往无法高效兼顾显存占用与推理速度。

**「方案」** vLLM-Omni 团队为 MAGI-2 实现了日构建（Day-0）支持，采用多头潜变量混合专家（MHL MoE）架构与 8 路 Ulysses 并行机制，将序列切分并结合 All-to-All 通信在本地完成专家选择与计算。在硬件优化方面，作者评估了 FlashInfer 后端的量化策略，发现将路由专家从 BF16 切换至 NVFP4 可将峰值 GPU 显存大幅降低约 84 GiB，而生成时间基本保持不变。此外，针对庞大的注意力计算开销，Sol-Attn 通过将序列划分为 64 个 token 的块并基于自适应阈值估算注意力，实现了显著的加速效果。为了克服权重加载瓶颈，系统还引入了分布式层级卸载（DLO）与计算和权重传输的流水线重叠机制，有效隐藏了数据传输延迟。

**「启示」** 该工作表明，通过结合专家量化、稀疏注意力近似与高效的通信重叠策略，在 vLLM-Omni 上落地超大规模 MoE 扩散模型不仅完全可行，还能在严格的显存约束下保持优异的生成性能。

**标签**: `#vLLM`, `#Mixture of Experts`, `#Diffusion Models`, `#GPU Optimization`, `#Model Parallelism`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普批评美联储为美国最大敌人并施压降息](https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html) ⭐️ 8.0/10

美国总统唐纳德·特朗普公开将美联储称为该国最危险的敌人，并再次要求降低借贷成本，尽管此前美联储在 2026 年 12 月 9 日的会议上将联邦基金利率目标区间上调至 4%至 4.25%。

rss · CNBC Finance · 12月28日 14:33

**「背景」** 美联储主席凯文·沃什在此前辩护加息决定时指出，11 月份的通货膨胀率为 3.7%，仍远高于美联储设定的 2%的目标水平。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Monetary Policy`, `#Economy`, `#Inflation`

---