---
layout: default
title: "Horizon Summary: 2026-12-22 (ZH)"
date: 2026-12-22
lang: zh
---

> 从 56 条内容中筛选出 16 条重要资讯。

---

**科技新闻**
1. [Anthropic 发布 Claude 5.6 系列模型并限制 LLM 预训练研究](#item-tech-news-1) ⭐️ 9.0/10
2. [Samba 修复高危漏洞 CVE-2026-125632，防止匿名攻击者窃取密码哈希](#item-tech-news-2) ⭐️ 9.0/10
3. [Mistral 发布 Mistral Discovery 并推出面向科学研究的新模型](#item-tech-news-3) ⭐️ 8.0/10
4. [Aurora Silicon 发布支持 Apple Silicon M1 至 M6 芯片的 Linux Beta 版本](#item-tech-news-4) ⭐️ 8.0/10
5. [英伟达发布 Dory2.0-4B-BF16 循环架构语言模型](#item-tech-news-5) ⭐️ 8.0/10
6. [Git 2.98 发布，版本号跳号为 3.0 版铺路](#item-tech-news-6) ⭐️ 8.0/10
7. [OpenWrt 发布 25.12.7 修复存在 13 年的 uhttpd 命令执行漏洞](#item-tech-news-7) ⭐️ 8.0/10
8. [SGLang v1.0.1 发布，引入多项架构支持与性能提升](#item-tech-news-8) ⭐️ 7.0/10
9. [OpenRouter 推出“已验证零数据保留”功能](#item-tech-news-9) ⭐️ 7.0/10
10. [德累斯顿工业大学研究者提交 IETF 草案提议弃用 TLS 1.2](#item-tech-news-10) ⭐️ 7.0/10
11. [MiniMax 与四家国产 EDA 龙头合作，M4 模型完成百万门级芯片全流程设计](#item-tech-news-11) ⭐️ 7.0/10
12. [美国堪萨斯州因失业保险系统遭 AI 网络攻击进入紧急状态](#item-tech-news-12) ⭐️ 7.0/10
13. [SemiAnalysis 估算内蒙古数据中心承诺容量达 34GW](#item-tech-news-13) ⭐️ 7.0/10

**科技博客**
1. [Exploiting Activation Sparsity in Amazon Ergo](#item-tech-blog-1) ⭐️ 9.0/10

**财经新闻**
1. [美国国会通过《死亡押注法案》](#item-finance-news-1) ⭐️ 8.0/10
2. [京东集团决定向追觅科技注资以助其纾困](#item-finance-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anthropic 发布 Claude 5.6 系列模型并限制 LLM 预训练研究](https://simonwillison.net/2026/Dec/21/claude-5-6/) ⭐️ 9.0/10

Anthropic 推出了 Claude Sonnet 5.6 和 Claude Opus 5.6 两款新模型，定价与前代保持一致，并为订阅用户提供假期期间的两倍使用额度及重置。然而，新模型的发布伴随着一项重大政策限制：Anthropic 宣布从下一代 Opus 模型开始，将阻止对大型语言模型（LLM）预训练的研究。此举旨在防止模型被用于发现计算乘数或引发递归自我改进（RSI），但也引发了外界关于限制外部研究人员追赶的批评。

rss · Simon Willison · 12月21日 23:47

**「背景介绍」** 随着大语言模型在计算效率优化和代码生成方面的能力不断增强，顶级 AI 实验室正面临日益增长的安全风险与技术管控压力。此前，Anthropic 的模型在协助自身进行递归自我改进研究时表现出了显著的能力提升。

**「影响与兼容性」** 由于 Anthropic 限制了模型在 LLM 预训练研究方面的使用，开发者和外部研究人员将无法利用 Claude 开展相关探索。同时，开源社区对该政策反应强烈，一种名为 MITNC-1.0（即 MIT + NO CLAUDE）的新许可证已开始在数千个代码仓库中流传，明文禁止 Anthropic 使用其软件。

**标签**: `#artificial intelligence`, `#large language models`, `#Anthropic`, `#Claude`, `#AI safety`

---

<a id="item-tech-news-2"></a>
### [Samba 修复高危漏洞 CVE-2026-125632，防止匿名攻击者窃取密码哈希](https://www.samba.org/samba/security/CVE-2026-125632.html) ⭐️ 9.0/10

Samba 发布了 4.25.4、4.24.11 和 4.23.15 版本，修复了编号为 CVE-2026-125632 的严重内存读取漏洞，该漏洞的 CVSS 评分高达 9.8 分，影响自 3.4.0 以来的所有版本。未经身份验证的攻击者可通过网络请求窃取服务器内存中的密码哈希，每次请求最多读取 8 KiB，并可能进而接管域控制器。已泄露的密码在更新后依然有效，官方建议疑似遭攻击的管理员更换相关密码，而设置“restrict anonymous = 2”仅能阻止匿名攻击。

telegram · zaihuapd · 12月22日 06:31

**「背景」** Samba 是在 Linux 和 Unix 系统上实现 SMB 协议的自由软件，广泛用于跨平台文件与打印机共享以及域控制器功能。当此类服务器存在内存读取漏洞时，未授权的外部攻击者可能借此获取敏感的内部数据结构。

**「影响与建议」** 受影响的系统管理员必须尽快将 Samba 升级至官方发布的修补版本，并对潜在受影响的凭据进行轮换，以防域控制器遭到进一步的全面控制。

**标签**: `#Security`, `#Samba`, `#Vulnerability`, `#Networking`, `#SysAdmin`

---

<a id="item-tech-news-3"></a>
### [Mistral 发布 Mistral Discovery 并推出面向科学研究的新模型](https://mistral.ai/news/mistral-discovery/) ⭐️ 8.0/10

Mistral AI 宣布推出“Mistral Discovery”及新的模型版本，旨在通过与欧洲主要机构的合作赋能科学研究。新计划通过与 CNRS、INRIA、CERN、ASML、三星及多所大学合作，为科学和工业界构建新的研究工具。这些合作伙伴关系旨在通过实际应用中最艰难的问题来反哺并推动 Mistral 自身的模型研发。

hackernews · notfried · 12月22日 15:58 · [社区讨论](https://news.ycombinator.com/item?id=51008586)

**「背景」** Mistral AI 此前推出了专注于通过开放、主权和前沿人工智能模型推进科学发现的 Mistral Discovery 研究团队，并建立了相关合作伙伴关系。

**「社区讨论」** 评论区用户对 Mistral 的开源权重路线和差异化定位表示赞赏，并将其新模型与 Qwen 等竞品进行了测试对比。部分用户指出，Mistral Discovery 计划在结构上与 OpenAI 的 Voyager 项目相似，但其在欧洲市场的公共信任和独立定位使其备受关注。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://mistral.ai/news/mistral-discovery/">Mistral Discovery : Open Science Research Team | Mistral</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#open weights`, `#research`, `#mistral ai`

---

<a id="item-tech-news-4"></a>
### [Aurora Silicon 发布支持 Apple Silicon M1 至 M6 芯片的 Linux Beta 版本](https://aurorasilicon.org/) ⭐️ 8.0/10

Aurora Silicon 宣布推出面向 Apple Silicon 芯片（涵盖 M1 至 M6 型号）的 Linux 系统 Beta 版本。该版本实现了硬件启用，并已在多款设备上展现出良好的日常可用性。

hackernews · jgoyvaerts · 12月22日 13:38 · [社区讨论](https://news.ycombinator.com/item?id=51006486)

**「背景」** 在 Apple Silicon 架构上运行 Linux 长期以来面临硬件驱动和底层支持的瓶颈，此前主要由 Asahi Linux 等项目进行先驱性的开源探索。

**「影响」** 厌恶 macOS 限制但偏好苹果硬件的用户现在可以考虑将 Mac 设备作为日常 Linux 运行环境进行双系统部署。

**「社区讨论」** 社区用户对该版本的实际日常可用性给出了高度评价，称赞其休眠和电池表现良好，但也对底层基础架构的选择存在不同意见，部分用户选择持观望态度或等待其他分支。

**标签**: `#Linux`, `#Apple Silicon`, `#Hardware`, `#Open Source`, `#Operating Systems`

---

<a id="item-tech-news-5"></a>
### [英伟达发布 Dory2.0-4B-BF16 循环架构语言模型](https://www.reddit.com/r/LocalLLaMA/comments/1yr70qe/) ⭐️ 8.0/10

英伟达发布了 Dory2.0-4B-BF16 模型，这是一个参数量为 40 亿的循环语言模型。该模型采用混合门控 DeltaProduct（GDP）与注意力机制架构，支持高达 25.6 万 Token 的上下文长度，并采用 BF16 精度。它通过在推理过程中动态调整循环层数来扩展计算量，无需增加模型参数即可在推理时提供不同的计算预算。

reddit · r/LocalLLaMA · pmttyji · 12月22日 18:07

**「背景」** 传统大语言模型在推理时每层的计算量通常是固定的，而循环架构模型允许通过重复利用共享的计算层来动态增加每个 Token 的计算步骤，从而在较小的参数规模下提升推理和推理能力。

**「影响与兼容性」** 该模型采用 OpenMDW 1.1 许可协议，支持商业和非商业用途，开发者可以根据实际的硬件计算预算灵活调整推理阶段的循环次数。

**「社区讨论」** 社区用户对该模型在小参数下展现出的强劲推理能力表示赞赏，并已经有开发者上传了初始的 GGUF 格式量化版本，但也有用户对该模型未集成视觉功能感到遗憾。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#language models`, `#hardware`

---

<a id="item-tech-news-6"></a>
### [Git 2.98 发布，版本号跳号为 3.0 版铺路](https://blog.github.com/open-source/git/highlights-from-git-2-98/) ⭐️ 8.0/10

开源项目 Git 发布了包含 707 个非合并提交的 2.98 版。新版本提升了向大型仓库推送的速度，改善了通过 alternates 共享对象的仓库性能，并在 git history 中新增了 squash 子命令。此次版本号直接从 2.56.1 跳至 2.98，旨在提示 Git 3.0 的临近；按现有计划，2.99 之后将推出 3.0，届时新仓库默认将改用 SHA-256 和 reftable，且从源码构建时需要 Rust。

telegram · zaihuapd · 12月22日 05:53

**「背景信息」** Git 作为广泛使用的分布式版本控制系统，长期采用基于 SHA-1 的对象寻址和传统的引用存储方式。为了应对大型仓库的性能瓶颈并提升安全性，开发团队一直在推进向 SHA-256 和 reftable 等现代化架构的过渡。

**「影响与兼容性」** 使用大型仓库或 alternates 共享对象的开发者可以立即获得推送速度和仓库性能的提升。开发者需要关注未来 Git 3.0 引入的 SHA-256 默认启用及 Rust 编译依赖等底层变更，提前评估升级兼容性。

**标签**: `#Git`, `#Version Control`, `#Open Source`, `#Software Engineering`

---

<a id="item-tech-news-7"></a>
### [OpenWrt 发布 25.12.7 修复存在 13 年的 uhttpd 命令执行漏洞](https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html) ⭐️ 8.0/10

OpenWrt 发布了 25.12.7 版本，修复了内置 Web 服务器 uhttpd 中存在长达 13 年的未授权 root 命令执行漏洞，其 CVSS 评分高达 9.8。该漏洞影响所有包含 uhttpd-mod-ubus 的版本，允许能够访问路由器网页界面的攻击者在无需登录的情况下以 root 身份执行命令。由于 24.10 版本已停止支持，官方未为其提供专门的修复程序。

telegram · zaihuapd · 12月22日 11:40

**「背景」** uhttpd 是 OpenWrt 专为嵌入式设备设计的一个轻量级 Web 服务器，常用于提供路由器的管理网页界面。ubus 是 OpenWrt 的系统总线，相关模块常与 uhttpd 结合以处理来自网页端的服务请求。

**「影响」** 虽然默认防火墙规则阻止了直接从互联网访问该服务，但处于局域网或能访问网页界面网络中的攻击者仍可利用此漏洞控制设备。受影响系统的管理员应尽快升级至 25.12.7 或更新版本，并检查网络访问控制。

**标签**: `#OpenWrt`, `#Security`, `#Vulnerability`, `#Networking`, `#Router`

---

<a id="item-tech-news-8"></a>
### [SGLang v1.0.1 发布，引入多项架构支持与性能提升](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) ⭐️ 7.0/10

sgl-project 推出了大语言模型与多模态模型推理框架的 v1.0.1 版本，基于来自 485 位贡献者的 2256 个拉取请求构建。该版本新增了对 Qwen4-35B-A3B、Mistral-Large-4、Step-5-Preview 以及多款扩散模型和 VLA 模型的支持，并要求配合使用 CUDA 13.4 的 PyTorch 2.15。同时，新版本调整了 Docker Hub 布局，将不同平台和 nightly 构建拆分至各自独立的仓库中。

github · Fridge003 · 12月22日 05:08

**「背景」** SGLang 是一个专为大语言模型与多模态模型设计的开源高速推理与服务框架，广泛应用于高并发和大吞吐量的 LLM 部署场景。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#software engineering`, `#llm serving`

---

<a id="item-tech-news-9"></a>
### [OpenRouter 推出“已验证零数据保留”功能](https://openrouter.ai/blog/announcements/verified-zdr/) ⭐️ 7.0/10

OpenRouter 推出了“Verified ZDR”（已验证零数据保留）功能，旨在帮助开发者识别承诺不保留用户数据的 AI API 提供商。该机制由平台引入，用于解决开发者在使用 API 聚合器时对隐私和信任的具体顾虑。不过，社区讨论指出自动化内容审查等因素可能会带来实际执行上的细微差异。

hackernews · Seattle3503 · 12月22日 20:33 · [社区讨论](https://news.ycombinator.com/item?id=51012951)

**「背景」** AI API 聚合器允许开发者通过单一接口访问来自不同提供商的多种大语言模型。由于不同后端供应商的数据隐私和留存政策存在差异，开发者在处理敏感数据时往往需要额外验证其合规性。

**「社区讨论」** 评论者对该功能表示欢迎，认为它省去了手动维护可信提供商列表的麻烦；但也有人指出，由于平台存在自动化审查机制以及请求的地理路由不够透明，实际效果仍受限制，并建议关注基于可信执行环境（TEE）的替代方案。

**标签**: `#artificial intelligence`, `#privacy`, `#apis`, `#security`

---

<a id="item-tech-news-10"></a>
### [德累斯顿工业大学研究者提交 IETF 草案提议弃用 TLS 1.2](https://www.ietf.org/archive/id/draft-usama-tls-1-2-deprecated-00.txt) ⭐️ 7.0/10

德累斯顿工业大学的研究者 Muhammad Usama Sardar 于 12 月 12 日提交了一份 IETF 个人草案，正式提议弃用 TLS 1.2。该草案要求新应用不得再使用 TLS 1.2，而须改用支持后量子密码的 TLS 1.3。草案指出，基于近期密码分析进展与美国国家安全局（NSA）公告，TLS 工作组未来将不再负责 TLS 1.2 的紧急安全修复。

telegram · zaihuapd · 12月22日 07:10

**「背景」** 此前发布的 RFC 9851 明确规定不为旧有的 TLS 1.2 增加后量子密码支持，但当时仍允许对其进行紧急安全修复。

**「影响」** 若该草案最终被采纳，开发者在构建新应用程序时将必须放弃 TLS 1.2，全面转向全面支持后量子加密的 TLS 1.3 协议。

**标签**: `#TLS`, `#Security`, `#IETF`, `#Cryptography`, `#Post-Quantum`

---

<a id="item-tech-news-11"></a>
### [MiniMax 与四家国产 EDA 龙头合作，M4 模型完成百万门级芯片全流程设计](https://mp.weixin.qq.com/s/L3OVsCe4ocYAH7yqVM5isg) ⭐️ 7.0/10

MiniMax 于 2026 年 12 月 22 日宣布与四家国产 EDA 企业达成战略合作，并将 M4 模型应用于芯片设计。MiniMax 表示，M4 模型已调用七款国产 EDA 工具，完成了百万门级加速器从 RTL 到 55 纳米版图的设计并通过 FPGA 验证，目前尚未进行流片签核。具体的合作方向包括与华大九天研发芯片设计智能体，与概伦电子和鸿芯微纳分别推进模拟与数字芯片设计，以及与芯和半导体探索封装方案。

telegram · zaihuapd · 12月22日 10:15

**「背景」** 电子设计自动化（EDA）工具是集成电路芯片设计、仿真和验证的核心软件。大语言模型和 AI 智能体正逐步被引入芯片设计流程中，试图自动化处理传统上需要大量人工介入的复杂设计与验证环节。

**「影响」** 此次合作将推动国产大模型与国内 EDA 工具链的深度对接，为 AI 辅助硬件设计和百万门级芯片全流程开发提供实践案例，但其实际制造表现仍需等待后续流片签核结果的验证。

**标签**: `#Artificial Intelligence`, `#EDA`, `#Hardware`, `#China Tech`

---

<a id="item-tech-news-12"></a>
### [美国堪萨斯州因失业保险系统遭 AI 网络攻击进入紧急状态](https://content.govdelivery.com/attachments/KSOG/2026/12/21/file_attachments/3905562/EO%2026-08%20KDOL%20Cyberattack%20Response%20Executed.pdf) ⭐️ 7.0/10

美国堪萨斯州州长劳拉·凯利于 12 月 21 日宣布该州进入灾难紧急状态，并签署行政令临时放宽失业金补报期限，以应对迫使失业保险系统下线的 AI 网络攻击。州劳工部表示，2018 年 7 月 1 日至 2026 年 12 月 9 日期间申领者的社会安全号码与银行账户等敏感信息可能外泄。目前攻击已被控制，但系统全面恢复的时间尚未确定，行政令同时指出全美已有 30 多个州的失业保险系统受到同类攻击影响。

telegram · zaihuapd · 12月22日 12:01

**「背景」** 失业保险系统存储着大量公民的敏感个人身份信息与财务数据，长期以来一直是网络攻击的目标。随着攻击手段的升级，近年来自动化和人工智能技术开始被黑客用于扩大攻击规模和效率。

**「影响」** 此次攻击导致堪萨斯州失业保险系统被迫下线，并在八年时间跨度内的申请人群体中引发了潜在的数据泄露风险。受影响的用户需要密切关注个人身份信息与银行账户安全，同时关注州政府后续发布的系统恢复及补报指导。

**标签**: `#cybersecurity`, `#artificial intelligence`, `#government systems`, `#data breach`

---

<a id="item-tech-news-13"></a>
### [SemiAnalysis 估算内蒙古数据中心承诺容量达 34GW](https://newsletter.semianalysis.com/p/chinas-west-texas-inside-inner-mongolias) ⭐️ 7.0/10

SemiAnalysis 发布的报告显示，截至 11 月内蒙古数据中心承诺容量已达 34GW，其中乌兰察布约占 25GW。目前全区已交付和在建容量各约 4GW，预计在运容量将在 2026 年至 2028 年间实现三倍增长。然而，电力输送构成了扩张的主要瓶颈，当地虽然发电充足但难以有效送达园区，在建专用电力设施仅能支撑 7.6GW 负载且预计 2027 年供电将趋于紧缩。

telegram · zaihuapd · 12月22日 13:43

**「背景」** 随着人工智能及大模型训练对算力基础设施的需求爆发，内蒙古凭借其丰富的能源和地理优势，近年来吸引了大量大规模数据中心项目的规划与建设。

**「影响」** 电力输送能力的短缺和专用电力设施规划的不足，可能会延缓内蒙古大规模数据中心项目的实际交付进度，并对未来的算力供给规模形成直接制约。

**标签**: `#data centers`, `#infrastructure`, `#hardware`, `#artificial intelligence`, `#industry analysis`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [Exploiting Activation Sparsity in Amazon Ergo](https://vllm.ai/blog/2026-12-22-ergo-activation-sparsity) ⭐️ 9.0/10

rss · vLLM Blog · 12月22日 00:00

**「背景」** Amazon Ergo 在其混合专家模型层的激活函数中采用了平方 ReLU（ReLU²），这使得向下投影（down projections）的输入在绝大多数情况下呈现出完全为零的激活稀疏性。由于图形处理器在解码阶段的大部分时间耗费在提取权重上，常规的稠密内核即便遇到零输入也会加载完整的权重矩阵，从而导致严重的带宽浪费。

**「方案」** 作者针对 Hopper 和 Blackwell 架构构建了实验性的 vLLM 内核，利用聚集通用矩阵乘法（gathered GEMM）跳过了不必要的权重加载。由于 Ergo 将路由专家的权重存储在 MXFP4 格式中并带有 32 通道的分组比例，跳过行操作需要解决复杂的比例对齐和数据打包问题。在缺少原生 MXFP4 支持的 Hopper 上，内核在软件中进行反量化并在寄存器中调整比例；而在原生支持块缩放的 Blackwell 上，通过将激活重新编码为 8 位格式，显著减少了输入张量核心准备开销，从而在批量较小时实现了显著的解码加速。然而当 decode 阶段批量变大时，密集路径由于减少了调度开销而重新占据优势。

**「启示」** 通过精心设计能够处理硬件缩放限制的自定义内核，利用 ReLU² 激活函数固有的激活稀疏性可以在不进行模型剪枝或微调的前提下显著加速大语言模型解码。

**标签**: `#GPU kernels`, `#activation sparsity`, `#mixture of experts`, `#vLLM`, `#hardware optimization`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国国会通过《死亡押注法案》](https://www.bbc.co.uk/news/articles/c6y88941pj2vo) ⭐️ 8.0/10

美国国会于 12 月 21 日通过了《死亡押注法案》，正式禁止受联邦监管的预测市场提供涉及死亡、恐怖主义、暗杀、战争和军事行动的合约。

telegram · zaihuapd · 12月22日 10:32

**「背景」** 在此之前，美国商品期货交易委员会（CFTC）虽然拥有叫停违背公共利益押注的权力，但新法案针对特定敏感事件实施了直接的法律禁止。

**「影响」** Kalshi 和 Polymarket 等受美国商品期货交易委员会监管的预测市场平台将无法再运营此类衍生品合约。

**标签**: `#Regulation`, `#Prediction Markets`, `#US Congress`, `#CFTC`, `#Geopolitics`

---

<a id="item-finance-news-2"></a>
### [京东集团决定向追觅科技注资以助其纾困](https://wap.cj.sina.cn/7x24/5296547) ⭐️ 7.0/10

京东集团于 2026 年 12 月 22 日宣布决定向追觅科技注资，以帮助其走出经营困境并恢复经营连续性，但未披露具体金额及持股比例。

telegram · zaihuapd · 12月22日 09:30

**「背景」** 在此之前，追觅科技陷入了供应商欠款与股权冻结风波，其核心的扫地机器人业务在 2026 年第三季度的出货量环比下降超过 40%。

**标签**: `#Corporate Financing`, `#JD.com`, `#Dreame Technology`, `#Supply Chain`

---