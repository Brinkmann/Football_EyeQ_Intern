# Football EyeQ · Week 1 Supervisor Meeting

*第一次导师会议*

## My understanding of the 12-week project

*我对 12 周项目的理解*

### Project aim

Football EyeQ uses football scanning drills to test whether AI can **reliably assess its own output**. The project aims to generate and validate **100 distinct drills** for on-pitch feasibility, meaningful differences, clarity for coaches and catalogue tag accuracy. [Project proposal](<../../01 Project Overview/Football EyeQ Can AI Check Its Own Work - Trustworthy Self-Assessment of AI-Generated Content.docx>)

> **项目目标**
>
> Football EyeQ 以足球扫描训练为案例，研究如何验证 AI 对自己生成内容的评审是否可信。项目目标是生成并审核 100 条有实质区别的练习，检查它们是否能在场上实施、彼此有区别、教练能照着执行，以及目录标签是否准确。 [项目提案](<../../01 Project Overview/Football EyeQ Can AI Check Its Own Work - Trustworthy Self-Assessment of AI-Generated Content.docx>)

### 12-week workflow

*12 周工作流程*

```mermaid
---
config:
  flowchart:
    wrappingWidth: 420
    rankSpacing: 28
---
flowchart TD
    W1["<b>Weeks 1–2 · Agree on review criteria</b><br/>第 1–2 周 · 对齐评审标准"]
    W3["<b>Weeks 3–5 · Build test cases and run the baseline</b><br/>第 3–5 周 · 建测试集并测自查基线"]
    W6["<b>Weeks 6–9 · Compare review methods and generate drills</b><br/>第 6–9 周 · 比较评审方法并生成练习"]
    W10["<b>Weeks 10–11 · Evaluate and add drills to the catalogue</b><br/>第 10–11 周 · 正式测量并录入目录"]
    W12["<b>Week 12 · Report, hand over and present</b><br/>第 12 周 · 报告、交接与汇报"]
    W1 --> W3 --> W6 --> W10 --> W12
```

#### Weeks 1–2 · Turn the literature into review criteria

I would use the AI evaluation literature to design the tests and published football research and coaching plans to define a good scanning drill. With the domain expert, I would confirm the catalogue template, **six tag types** and what counts as **a meaningful difference**. I would turn feasibility, distinctness, clarity for coaches and tag accuracy into specific review questions.

**Output** is a draft rubric and a few examples for expert calibration.

> **第 1–2 周 · 把文献变成可执行的评分标准**
>
> 我会参考 AI 评审研究来设计测试，用足球文献和公开教案来定义好的扫描练习。与领域专家确认目录模板、六类标签和「实质不同」的判断标准，再把场上可行性、练习差异、教练能否照做和标签准确性写成逐项可回答的问题。**产出**是评分表草案和几条用于专家试评的示例教案。

#### Weeks 3–5 · Pilot the test and measure the baseline

I would keep intact versions of valid drills and make paired copies with **one deliberate change each**. For example, keep the instruction to check a signal before receiving the ball, then remove what the player should do after seeing it. I would ask the generator to review its own work without a dedicated rubric, record whether it catches the target flaw or flags a valid version, and keep **a separate set of drills for final evaluation**.

**Outputs** are test cases with reference labels, baseline results and an initial review workflow.

> **第 3–5 周 · 做小试并测自查基线**
>
> 从合格教案制作配对样本，保留原版，并在另一个版本中只改一处。例如，保留「接球前看信号」的指令，删掉看到信号后该怎么行动。请生成模型直接自查，不提供专门的评分表。记录它有没有指出目标缺陷、有没有误判合格版本，并留出一批独立教案供最终测量。**产出**是带参考答案的测试样本、基线结果和初版自查流程。

#### Weeks 6–9 · Compare review methods and generate drills

On the same pilot drills, I would compare **unaided self-review**, **self-review with the rubric**, and **review by a model from another family** using the same rubric. I would use misses and false alarms to revise the rubric and prompts, then freeze them before final evaluation. In parallel, I would generate candidates from published football research and coaching plans, aiming for 100 meaningfully distinct drills. I would ask the expert to review a sample criterion by criterion without seeing the model verdicts.

**Outputs** are candidate drills, expert judgements, pilot results and a versioned review configuration.

> **第 6–9 周 · 比较评审方法并生成练习**
>
> 我会在同一批小试教案上比较生成模型直接自查、同一模型按评分表自查，以及另一模型家族按同一评分表评审。根据漏判和误报调整评分表和提示词，在正式测量前固定版本。同时依据已发表的足球文献和公开教案生成候选练习，以 100 条有实质差异的练习为目标。请专家在看不到模型判定的情况下独立抽评，并逐项记录判断。**产出**是候选教案、专家标注、小试结果和固定版本的评审配置。

#### Weeks 10–11 · Measure reliability and complete the catalogue upload

I would run the frozen configurations on the held-out drills, report **planted-flaw detection** and **false alarms on valid drills**, and calculate **criterion-level agreement** on the expert-labelled sample. I would record typical misses and disagreements and use them to decide which items in the candidate drills need human review. After confirming the tags, I would add the drills to the catalogue.

**Outputs** are final evaluation results, guidance on cases requiring human review and 100 checked, tagged drills in the catalogue.

> **第 10–11 周 · 测量可信度并完成目录录入**
>
> 用固定配置评审此前留出的教案，汇总预置缺陷检出率和合格教案误报率，并在有专家标注的样本上计算逐项一致率。记录典型漏判和分歧，用这些发现来决定候选教案中哪些项目需要人工复核，确认标签后录入目录。**产出**是最终评估结果、仍需人工复核的情形，以及 100 条已检查、已标注并录入目录的练习。

#### Week 12 · Hand over the method, code and findings

I envisage a **configurable review workflow**. For example, a Python script could load the drills, rubric, prompts and model settings, use an existing tool for batch model calls, and check required fields, allowed tags and consistency where player counts are stored as structured fields. **For new drills**, it would export criterion-level verdicts, supporting evidence and review flags. **Given reference labels**, it would also report detection, false alarms, agreement and specific disagreements. Keeping the rubric and catalogue rules in configuration would make it easier to adapt the workflow to other domains.

**Outputs** are the design notes, rubric, runnable code and configuration, sample data and run instructions, plus a report and presentation covering findings and limitations.

> **第 12 周 · 交付方法、代码和研究结论**
>
> 我理解的代码交付是一套可配置的评审流程。例如，用 Python 脚本读取教案、评分表、提示词和模型配置，借助现成工具批量调用模型，并用代码检查必填字段、标签取值和人数是否一致（如果人数有结构化字段）。审核新教案时输出逐项判定、依据和复核标记。输入带参考标注的样本时，再汇总检出、误报、一致率和具体分歧。把评分标准和目录规则放在配置里，方便接手的人在其他场景复用。**产出**是设计说明、评分表、可运行的代码与配置、示例数据和运行说明，以及总结发现与局限的报告和汇报。

I would like to confirm the workflow and code handover scope first, then use the literature below to discuss how to design the rubric and pilot.

> 我想先与导师确认这个流程和代码交付范围，再用下面的文献讨论评分标准和小试怎么设计。

## Week 1 · AI self-evaluation bias and football scanning

*AI 自评偏差与足球扫描*

### 1. Self-preference in rubric-based evaluation

Pombal, Rei & Martins · COLM 2026 · [Self-Preference Bias in Rubric-Based Evaluation of Large Language Models](https://arxiv.org/html/2604.06996v3)

- **Sections reviewed** §§2.1 and 3, Table 1 and Appendix Table 27. On verifiable instruction-following and coding tasks, the authors count how often a judge passes criteria that the reference marks as failed.
- **Summary** On LiveCodeBench, GPT-5 achieved **97%** criterion-level accuracy. Among criteria that should have failed, it passed about **38.0%** for its own outputs versus a mean of **1.9%** across generators from other model families. These rates come from a specific coding benchmark.
- **Application to Football EyeQ** Have one model use a fixed rubric to review drills it generated and drills from other models. Match flaw type and difficulty across groups and report the false-pass rate (incorrect passes ÷ known failures) and counts by source.

> **大语言模型逐项评分中的自我偏好**
>
> - **查看内容** §2.1、§3、表 1 和附录表 27。作者用可程序验证的指令遵循和代码任务，统计参考结果判定未达标、却被模型评审判通过的条目。
> - **文献总结** 在 LiveCodeBench 上，GPT-5 的逐项评审准确率为 **97%**。在已知未达标的条目中，它对自身输出的错误放行率约为 **38.0%**，对其他模型家族生成器的平均值约为 **1.9%**。这是一个特定代码基准上的结果。
> - **项目可采纳点** 让同一模型按同一评分表评审自己和其他模型生成的教案。两组放入难度相近的同类缺陷，按来源报告错误放行率（错放数 ÷ 已知未达标条目数）及原始计数。

### 2. Self-preference and order effects in summary evaluation

Panickssery, Bowman & Feng · NeurIPS 2024 · [LLM Evaluators Recognize and Favor Their Own Generations](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=4)

- **Sections reviewed** §§2.4–2.6 and Figure 4. The study compares pairwise judgements, individual scores and human preferences on two news summarisation datasets, then tests the effect of swapping presentation order.
- **Summary** Some models favoured their own summaries. GPT-4 showed especially strong pairwise self-preference, exceeding the quality gap in human judgements. Swapping the order reversed **25%** of GPT-4's pairwise preferences.
- **Application to Football EyeQ** Hide authorship when the expert and model assess the same drills. If using pairwise comparison, show each pair in both orders, record reversals and send those cases for expert review.

> **摘要评审中的自我偏好与顺序效应**
>
> - **查看内容** §§2.4–2.6 和图 4。作者在两组新闻摘要上比较成对评审、单篇评分与人工偏好，并测试交换呈现顺序的影响。
> - **文献总结** 部分模型更偏好自己的摘要，GPT-4 的成对自我偏好尤为明显，超过人工评审看到的质量差距。交换顺序后，GPT-4 有 **25%** 的成对偏好发生反转。
> - **项目可采纳点** 专家和模型评审同一批教案时，隐藏生成来源。如果采用成对比较，把同一对教案按 A/B 和 B/A 各评一次，记录反转并请专家复核。

### 3. Scanning to play forward in a Christchurch United U12 session

FIFA Training Centre · 2026 · [Christchurch United FC: Scan to play forward](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php)

- **Sections reviewed** Part 2, a four-quadrant rondo, and Part 4, a 3v3 possession game with two neutrals. In the rondo, the neutrals support across quadrants. In the 3v3 game, the team in possession moves the ball from one end neutral to the other via the central zone.
- **Summary** The rondo links scanning before reception to a decision. Players check passing lanes and whether a neutral is available, then decide whether to pass, wait or use a different option.
- **Application to Football EyeQ** Use the rondo as a reference for writing drills. Check that each drill specifies the setup, roles and rules, and tells players when to look, what to look for and how to act on what they see.

> **基督城联队 U12 课例中的扫描与向前推进**
>
> - **查看内容** Part 2 四区抢圈与 Part 4 的 3 对 3 加两名中立球员。四区抢圈中，两名中立球员为不同区接应。3 对 3 练习要求持球队在中区组织传球，把球从一端的中立球员推进到另一端。
> - **课例总结** 抢圈把接球前的观察变成一个具体决定。球员先看传球线路和中立球员能否接应，再决定直传、稍等或改走其他线路。
> - **项目可采纳点** 用四区抢圈作为教案写法的参考。评分时检查教案是否写明场地、角色和规则，以及球员何时看、看什么、看到后怎么行动。

### 4. How English Premier League players scan

Jordet et al. · *Frontiers in Psychology*, 2020 · [Scanning, Contextual Factors, and Association With Performance in English Premier League Footballers: An Investigation Across a Season](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

- **Sections reviewed** Abstract, the Scanning variable in Methods, and Results. The study analyses **9,574 possessions** by **27 players** at one Premier League club across **21 home matches**. It defines a scan as an active head turn away from the ball before receiving it.
- **Summary** Scan frequency varied by position and opposition pressure and was lower under tight pressure. After accounting for player differences and pass difficulty, it had a small positive association with pass completion. The evidence comes from match footage of elite adult players.
- **Application to Football EyeQ** Define an observable action for coaches, such as turning the head before reception to check space or an opponent. Judge whether the drill creates a realistic opportunity to scan given the role, space and defensive pressure.

> **英超俱乐部球员如何扫描**
>
> - **查看内容** 摘要、Methods 中的 Scanning 变量及结果。研究分析一家英超俱乐部 **27 名球员**在 **21 场主场比赛**中的 **9,574 次控球情境**，把接球前主动转头、短暂转离球的动作记为一次扫描。
> - **文献总结** 扫描频率随场上位置和对手压力变化，在紧逼下较低。考虑球员差异和传球难度后，扫描频率与传球完成概率呈小幅正关联。证据来自成年精英球员的比赛录像。
> - **项目可采纳点** 把「接球前转头查看空当或对手」写成教练可观察的动作。按球员角色、空间和防守压力判断练习是否给了球员合适的扫描机会。

## Week 2 · Judge testing and drill design

*评审测试与训练设计*

### 5. Finding judge blind spots with planted flaws

Doddapaneni et al. · EMNLP 2024 · [Finding Blind Spots in Evaluator LLMs with Interpretable Checklists](https://aclanthology.org/2024.emnlp-main.911.pdf)

- **Sections reviewed** §§3.2–3.5 and 5, and Tables 2–3. The study used **2,400** edited answers, including **516** edits designed to preserve quality. Targeted edits include omitting key information, changing numbers and reordering steps.
- **Summary** In basic single-answer grading with explanations, GPT-4-Turbo gave **57%** of the instruction-following defect cases the same score as their originals. Comparing the two versions reveals specific flaws that the overall score can miss.
- **Application to Football EyeQ** Take an expert-approved 3v3 plus two neutrals drill. Keep the original with eight players, make one copy that declares seven, and paraphrase another copy without changing its meaning. Check whether the judge identifies the count mismatch and flags either valid version in error.

> **用预置缺陷找出模型评审的盲点**
>
> - **查看内容** §§3.2–3.5、§5 和表 2–3。研究制作了 **2,400 条**修改版答案，其中 **516 条**按设计保持原有质量。改动包括省略关键信息、更改数字或调换步骤。
> - **文献总结** 在要求解释分数的基本单篇评分中，GPT-4-Turbo 对 **57%** 的指令遵循缺陷给出了与原版相同的分数。原版和缺陷版的对照能揭示总分漏掉的具体问题。
> - **项目可采纳点** 选一条专家认可的 3 对 3 加两名中立球员教案。保留总人数为 8 的原版，制作一条只把总人数写成 7 的缺陷版，再做一条仅改措辞的合格版。看评审能否指出人数矛盾，以及是否误报合格版本。

### 6. Calibrating automated review with human judgements

Shankar et al. · UIST 2024 · [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

- **Sections reviewed** §3, Figure 2 and §7.3.1. EvalGen uses human ratings of example outputs to select candidate code checks and LLM prompts for binary criteria.
- **Summary** In the nine-person qualitative study, seeing new errors led participants to add criteria. Borderline cases also led them to refine existing criteria.
- **Application to Football EyeQ** Pilot the rubric with a football expert on clear passes, clear failures and borderline drills, recording reasons by criterion. Once the template is available, check required fields and allowed tag values in code. Freeze the rubric and measure model–expert agreement on a separate set.

> **用人工试评校准自动评审**
>
> - **查看内容** §3、图 2、§7.3.1。EvalGen 根据人工对样例的好坏判断，筛选二元评分项对应的程序检查和模型评审提示词。
> - **文献总结** 在九人质性研究中，参与者看到新的错误类型后会补充准则，也会根据边界案例细化原有标准。
> - **项目可采纳点** 请足球专家先试评合格、不合格和边界教案，记录每项判定的理由。模板确定后，可用程序检查必填字段与标签取值。固定评分表后，用独立样本测模型与专家是否同判。

### 7. A scanning intervention for youth female football players

Hintermann et al. · *Frontiers in Sports and Active Living*, 2025 · [“Heads Up Girls!” a training intervention to improve scanning behavior in youth female football](https://doi.org/10.3389/fspor.2025.1602099)

- **Sections reviewed** §2.2, Tables 1–2 and the supplementary playbook. The five-week quasi-experiment involved **36 Swiss U19 female players**. Its four small-sided game formats and four drills include a task where a player checks a hand signal behind them before adjusting their receiving position and body orientation. [Supplementary playbook download / 补充手册下载](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12245709/supplementaryFiles)
- **Summary** Mean scans per situation rose from **0.88 to 1.44** in the intervention group and from **0.61 to 0.92** in the control group. The group-by-time interaction did not reach statistical significance (*p* = 0.203), so the difference in improvement remains uncertain.
- **Application to Football EyeQ** Vary the cue players see when they scan, for example by changing the signal from a teammate. Evaluate whether the cue changes the next decision about positioning, body orientation or passing.

> **青少年女足的扫描训练干预**
>
> - **查看内容** §2.2、表 1–2 和补充手册。五周准实验纳入 **36 名瑞士 U19 女足球员**。训练方案提供四种小场比赛和四项专项练习，其中一项让球员接球前查看身后手势，再调整接球位置和身体朝向。
> - **文献总结** 干预组平均扫描次数从每个情境 **0.88 次增至 1.44 次**，对照组从 **0.61 次增至 0.92 次**。组别与时间的交互效应未达统计显著（*p* = 0.203），两组增幅差异仍有不确定性。
> - **项目可采纳点** 让扫描时看到的信息发生变化，例如队友每轮举不同手势。评分时检查这种变化是否会影响球员接下来的站位、身体朝向或传球选择。

## Proposed pilot and supervisor discussion

*拟议试验与导师讨论*

1. **Agree on the rubric.** Request the catalogue template, definitions for the six tag types and a few accepted drills. Confirm the target age and ability range, which flaws warrant automatic rejection, and when a change in player count or pitch size makes a drill distinct.
2. **Compare three review settings.** Use the same held-out drills for (1) unaided self-check by the generator, (2) self-check with a fixed rubric and (3) review by another model using that rubric. Use the expert’s criterion-level judgements as the reference.
3. **Report detection, false alarms and agreement.** Report planted-flaw detection (target flaws detected ÷ flaws planted), false alarms on valid drills (valid drills incorrectly flagged ÷ all valid drills) and criterion-level model–expert agreement (matching verdicts ÷ comparable verdicts).

> 1. **先对齐评分标准** 请导师提供目录模板、六类标签定义和几条已接收的教案。与足球专家确认目标年龄和水平、哪些缺陷应直接判不合格，以及人数或场地变化何时构成不同练习。
> 2. **比较三种评审方式** 对同一批留出教案比较①生成模型直接自查、②同一模型按固定评分表自查、③另一模型按同一评分表评审。专家的逐项判定作为对照。
> 3. **汇报检出、误报与一致率** 记录预置缺陷检出率（检出的目标缺陷数 ÷ 植入数）、合格教案误报率（被误标的合格教案数 ÷ 合格教案总数），以及逐项的模型与专家一致率（同判次数 ÷ 可比较判定数）。

---

**Local reading notes / 本地阅读笔记**　[Reading guide / 阅读指南](<../../02 Research and References/Literature/Football_EyeQ_Weeks_1-2_Literature_Guide.md>) · [Detailed summaries / 精读总结](<../../02 Research and References/Literature/Football_EyeQ_Weeks_1-2_Literature_Summaries.md>) · [Plain Chinese notes / 中文易读版](<../../02 Research and References/Literature/Football_EyeQ_Weeks_1-2_中文易读版.md>)

**Preparation** The `literature-review` skill guided synthesis and verification against the selected sources. [Kassis et al. (2026), *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents*](https://arxiv.org/abs/2609.00065)

> **整理方法**
>
> 按阅读笔记汇总已选来源，并用 `literature-review` 核对原文。

---

## Delivery options for supervisor discussion

*供导师讨论的代码交付与使用形式*

I would like to make the review workflow usable by someone with no programming background. A Python script can provide the reusable evaluation code, while a web or desktop interface lets a coach import drills, start a review and read the results. **My current preference is a simple hosted web interface with Python handling the review tasks.** I would like to agree on the expected users and handover scope with the supervisor.

> 我希望没有编程背景的人也能使用这套评审流程。Python 脚本可以提供可复用的评估代码，网页或桌面界面让教练导入教案、开始评审和查看结果。**我目前倾向于简单的托管网页，由 Python 处理评审任务。** 我想先与导师确认预期使用者和交付范围。

### Comparing delivery options

| Option | How the user runs a review | Handover considerations |
| --- | --- | --- |
| **Python script** | Runs a command with the input file and review configuration. | Requires Python, dependencies and API configuration. Suitable for a technical colleague who will maintain or rerun experiments. |
| **Hosted web interface with Python** | Opens a URL, imports drills, selects a review preset and clicks Start. | Python and dependencies run on the server. The handover needs deployment instructions and an agreed owner for hosting and API access. |
| **Packaged desktop application** | Launches an application and selects the input file. | Can include Python and its dependencies. Windows and macOS versions need separate builds and checks. |

> **交付形式比较**
>
> - **Python 脚本** 通过命令指定输入文件和评审配置。使用者需要安装 Python、依赖库并配置 API，适合负责维护和复跑实验的技术同事。
> - **托管网页加 Python** 使用者打开网址、导入教案、选择评审预设并点击开始。Python 和依赖运行在服务器上，交接时需要部署说明，并明确托管和 API 的负责人。
> - **打包的桌面应用** 使用者启动应用并选择输入文件。可以把 Python 和依赖一起打包，Windows 和 macOS 需要分别制作和验证。

Streamlit is one possible way to add a web interface to the Python workflow. It supports multiple-file and directory uploads. PyInstaller is one possible tool for packaging a desktop version with its Python runtime. These are implementation options to discuss. [Streamlit deployment](https://docs.streamlit.io/deploy/concepts/dependencies) · [Streamlit file uploads](https://docs.streamlit.io/develop/api-reference/widgets/st.file_uploader) · [PyInstaller packaging](https://pyinstaller.org/en/stable/operating-mode.html)

> Streamlit 可以给 Python 流程添加网页界面，支持多文件和文件夹上传。PyInstaller 可以把桌面版本与 Python 运行环境一起打包。这些都是供讨论的实现选择。

### Importing and reviewing 100 drills

**One Excel or CSV file can contain all 100 drills**, with one drill per row and columns for ID, title, instructions and tags. If the drills already exist as separate files, the interface could accept multiple files in one submission. Drills generated within the application could be selected directly for review.

> **100 条教案可以放在一个 Excel 或 CSV 文件里**，每行一条，包含编号、标题、训练说明和标签。如果已经是独立文件，界面可以支持一次选择多个文件。在应用内生成的教案，也可以直接选择后进入评审。

1. **Import and preview.** Show the number of drills found and let the user check that the text and fields were read correctly.
2. **Choose a review preset.** Select the model or models and a fixed version of the rubric and prompts.
3. **Start the batch.** Run rule checks and model reviews for each drill, with a separate check for duplication across the set.
4. **Follow progress and inspect results.** Show completed, pending and failed items, alongside findings that need human review.
5. **Export one results file.** Include drill IDs, criterion-level verdicts, supporting evidence, model details and a summary. When reference labels are supplied, also calculate detection, false alarms and agreement.

> **批量操作流程**
>
> 1. **导入并预览** 显示识别出的教案数量，检查正文和字段是否读取正确。
> 2. **选择评审预设** 选择模型，以及固定版本的评分表和提示词。
> 3. **开始批量任务** 逐条执行规则检查和模型评审，再对整批教案检查重复。
> 4. **查看进度与结果** 显示已完成、待处理和失败的项目，以及需要人工复核的问题。
> 5. **导出一份结果文件** 包含教案编号、逐项判定、依据、模型信息和汇总。有参考标注时，再计算检出率、误报率和一致率。

### Reducing waiting time and recovering from failures

The Python workflow could **review several drills concurrently**, with the number of active requests adjusted to each provider's API limits. For example, a completed request could immediately make room for the next drill. Actual processing time depends on model response times, input length and available API quotas. [Example API rate limits](https://aistudio.google.com/docs/rate-limits)

> Python 流程可以**同时评审多条教案**，根据各供应商的 API 限制调整并发数量。一条完成后，立即处理下一条。实际耗时取决于模型响应速度、输入长度和可用 API 额度。

For a hosted version, I would run the batch in the background, save each completed result and show progress such as **37/100 completed**. The user could retry failed items and return to the saved batch after refreshing the page. The report would show incomplete requests and their error messages. Model IDs and rubric and prompt versions would be recorded with the results so that experiments can be traced and rerun.

> 对托管网页，我会让批量任务在后台运行，逐条保存结果，并显示类似 **37/100 已完成**的进度。使用者可以重试失败项目，刷新页面后也能返回已保存的任务。报告会列出未完成的请求及错误信息。结果同时记录模型 ID、评分表和提示词版本，方便追溯和复跑实验。

### Proposed handover and decisions to confirm

The proposed package would contain **the review code, rubric and prompts, model configuration examples, an input template, sample results and run or deployment instructions**, together with the agreed user interface.

> 拟议交付包括**评审代码、评分表与提示词、模型配置示例、输入模板、结果示例，以及运行或部署说明**，再配上与导师确认的操作界面。

- **Intended users.** Will technical colleagues rerun experiments, will coaches review new drills, or will both groups use the tool?
- **Delivery form.** Which interface should be included within the internship scope?
- **Input format.** Can the catalogue template define the columns in one spreadsheet, and are separate-file uploads needed?
- **Ongoing operation.** Who will maintain the application and provide hosting and model API access after the internship?
- **Acceptance.** Is the expected outcome a working research prototype, or a service the company plans to use regularly?

> **希望与导师确认的事项**
>
> - **预期使用者** 技术同事复跑实验、教练审核新教案，还是两类人都会使用？
> - **交付形式** 实习范围内应包含哪种操作界面？
> - **输入格式** 能否按目录模板确定一张表的字段，是否需要上传独立文件？
> - **后续运行** 实习结束后由谁维护应用，提供托管和模型 API？
> - **验收预期** 交付能运行的研究原型，还是公司准备持续使用的服务？
