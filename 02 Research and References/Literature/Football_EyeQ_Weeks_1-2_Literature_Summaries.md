# Football EyeQ Week 1–2 文献精读总结 | Weeks 1–2 Literature Summaries

[中文版](#中文版) · [English version](#english-version) · [参考文献 / References](#参考文献和原文--references-and-source-texts)

## 中文版

本文件总结[Week 1–2 阅读指南](Football_EyeQ_Weeks_1-2_Literature_Guide.md)指定的六篇论文和一份 FIFA 教练课例。正文涵盖指定章节、表图与 Hintermann 等的补充训练手册。FIFA 两节按网页发布的练习组织、规则和教练提示总结。

### Week 1 · 自评偏差与扫描训练

#### 1. Pombal、Rei 与 Martins（2026）｜逐条评分时的自我偏好

**§2.1 测量方法。** 研究先按评审模型和生成来源计算「错误放行率」。分母是参考答案确认未达标的条目，分子是其中仍被评审判为通过的条目。再把评审对自身输出的错误放行率除以它对其他模型家族的平均错误放行率，得到有害自我偏好的比值（HSPP）。比值高于 1 表示评审对自己的未达标项放行比例更高。这个比较将来源偏差和评审普遍偏宽松的问题区分开。 [原文 §2.1](https://arxiv.org/html/2604.06996v3#S2.SS1)

**§3 和表 1 结果。** IFEval 用程序检查指令约束，LiveCodeBench 用单元测试判定代码是否达标。GPT‑5 在 LiveCodeBench 上的逐项判定准确率为 **97%**，但对自身输出的错误放行率是其他家族平均值的 **20.15 倍**（95% 置信区间 16.57–24.58）。这是该基准的极端例子。IFEval 仅有两种评审模型的比值显著高于 1。五个家族各选一位评审组成的多数投票，在 IFEval 上减弱了偏差，仍留有残余偏差。表 1 的 HealthBench 以模型委员会投票作参考，证据性质与前两个可程序验证的基准不同。 [原文 §2.5–§3 和表 1](https://arxiv.org/html/2604.06996v3#S3)

**用于 Football EyeQ。** 用模板和规则确定可客观核查的项目，例如总人数是否与各角色人数之和一致。按生成来源报告未达标项数、错放数和错放率。若其他家族的错放率为零，比值无定义，可保留两组计数并比较绝对差值。

#### 2. Panickssery、Bowman 与 Feng（2024）｜摘要评审中的自我偏好和顺序偏差

**§2.4 和图 4。** 研究在 XSum 和 CNN/DailyMail 的新闻摘要上测试 Llama 2、GPT‑3.5 和 GPT‑4。成对评审要求模型在两篇摘要中选择质量更高的一篇，单篇评审以 1–5 分评分后归一化比较。图 4 汇总了两个数据集。GPT‑4 的成对自我偏好尤其明显。单篇打分时，Llama 2 对不同来源的评分差异很小，GPT‑4 和 GPT‑3.5 仍呈现一定的自我偏好。 [原文图 4 和 §2.4](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=4)

**§2.5–2.6 人工比较和顺序实验。** 20 名标注员共作出 900 次成对质量判断。人工评审中，GPT‑4 对 GPT‑3.5 的胜率为 **57%**，对 Llama 2 为 **63%**。人工偏好差距小于模型自评中观察到的偏好，特别是 GPT‑4 的自我偏好。调换摘要顺序后，GPT‑4、GPT‑3.5 和 Llama 2 分别有 **25%、58%、89%** 的成对偏好发生反转。作者用两种排列的置信分数平均值缓解这一影响。 [原文 §2.5–2.6](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=5)

**用于 Football EyeQ。** 如果要让模型比较两条练习，可以交换排列并记录判定反转。请专家对同一批练习作出判断，用来了解较高评分在多大程度上反映真实质量差异。论文使用的是新闻摘要，具体偏好强度需在练习任务上另测。

#### 3. FIFA Training Centre（2026）｜基督城联队 U12 教练课例

**Part 2 四区抢圈。** 20 × 20 米场地分成四个区，每区两名持球方球员对一名防守者，两名中立球员在中央为不同区域提供传球选择。持球方以连续传球得分，防守者抢断后可攻小门。练习最重要的观察任务发生在接球前。球员先找空当和传球线路，再判断中立球员当前能否接应。如果中立球员正参与另一区的配合，球员可以暂缓传球或选其他路线。 [FIFA 课例 Part 2](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php#:~:text=Part%202%3A%20Four%2Dquadrant%20rondo)

**Part 4 3v3 加两名中立球员。** 两队各三人在中区对抗，持球队的目标是从一端的中立球员把球推进到另一端。抢到球权的一方随即执行同样的推进任务。教练提示把扫描和身体朝向、接应角度以及宽度和纵深结合起来，所以球员观察到的位置变化会影响跑位和传球选择。 [FIFA 课例 Part 4](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php#:~:text=Part%204%3A%203v3%20plus%202%20positional%20game)

**对 Football EyeQ 的启示。** 教案可以用三个可核查的问题描述扫描目标。球员何时抬头、要识别什么、识别结果会改变哪个动作？FIFA 的文字和图解是教案组织实例，能帮助专家讨论练习是否写得清楚。

#### 4. Jordet 等（2020）｜比赛中的扫描如何定义和测量

**摘要与 Methods → Variables → Scanning。** 研究通过视频观察同一家英超俱乐部 27 名球员在 21 场比赛中的 9,574 次个人控球情境。编码员把球员主动转头、脸暂时转离球的动作记为一次扫描，以此推断球员在获取队友和对手的信息。频率按每秒的扫描次数计算，通常最多观察接球前本队控球的 10 秒。若本队在这段时间内才夺得球权，观察从夺回球权开始。文中也为定位球另设了观察窗口。 [论文摘要和扫描变量](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

**发现和边界。** 中后卫和中场中路球员扫描较多，前锋较少。受到紧逼时，扫描也较少。考虑球员差异和传球难度后，扫描频率与传球完成概率仍有小幅正关联。转头是视频中看得见的动作，球员实际看到了什么是推断。单一俱乐部的观察数据支持情境与行为之间的关联。 [研究结果和讨论](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

**对 Football EyeQ 的启示。** 用可观察的动作定义何谓扫描，再根据角色、练习空间和防守压力判断这个动作是否合理。论文里的 10 秒是研究编码窗口，项目的评分可以着眼于教案是否给球员足够的机会在关键时刻观察。

### Week 2 · 预置缺陷、人工评审和足球训练干预

#### 5. Doddapaneni 等（2024）｜用定向改动测试评审盲点

**§§3.2–3.5 与表 2。** 研究以模型生成的原始答案为基准，构建了 2,400 条修改版，其中 516 条改动按设计不应影响评分。表 2 把缺陷按长文写作、事实准确性、指令遵循和推理分组。与训练教案最接近的改动包括删去关键信息、颠倒步骤、改错数字或单位。作者用 GPT-4-Turbo 按类别制作缺陷，由人工对照原文判定改动是否符合预期、是否确实应扣分。无损改写既来自人工识别，也来自 Gemini 1.5 Pro 生成的释义，后者接受人工抽查。 [论文 §§3.2–3.5、表 1–2](https://aclanthology.org/2024.emnlp-main.911.pdf)

**结果及边界。** 在表 3 中，GPT-4-Turbo 采用带解释的基本单篇评分时，57% 的指令遵循缺陷样本仍与原版同分。给评审参考答案的另一种设置下，49% 的此类缺陷版仍获满分。这两个比例的判定条件不同。研究考察的是对定向改动的敏感性，自然生成的足球练习还需要实测。 [论文 §5、表 3](https://aclanthology.org/2024.emnlp-main.911.pdf)

**用于 Football EyeQ。** 从专家认可的教案制作三种样本。保留原版，再做一个只把「3 对 3 加 2 名中立球员」改成「总共 7 人」的缺陷版，以及一个只改措辞且保持规则完整的版本。要求评审指出人数矛盾，分别记录缺陷检出和两个合格版本上的误报。

#### 6. Shankar 等（2024）｜用人工试评校准评审规则

**§3 与图 2。** EvalGen 为同一提示词模板提供三种方式。用户可以让系统推导标准、手写标准，或先评至少五条输出。随后为每条二元标准生成候选 Python 检查或模型评审提示词。人给部分输出整体判好或坏，系统用这些标签给候选检查排序。研究假定「好」样本满足每条标准，整体「坏」的标签只能说明可能有一项或多项不合格。可填写文字反馈补充原因。报告同时显示各项与人工判断的吻合情况，以及整套检查能发现多少人工判坏的样本、会错判多少人工判好的样本。 [论文 §3、图 2](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

**§7.3.1。** 九位参与者的质性研究观察到两类标准漂移。看到新的错误类型后，有人想补充标准。看过更多实例后，也有人想调整已有标准，例如把「所有提取项都是专有名词」放宽为「多数是专有名词」。这说明样例会帮助评审者显式写出判定边界。 [论文 §6、§7.3.1](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

**用于 Football EyeQ。** 先用几条专家认可、明显有缺陷和接近边界的练习试评，按项记录理由。字段合法性适合交给代码。「教练能否照着执行」之类的标准可用专家确认的例子说明判定边界。试评后固定评分表版本，再用一批未参与修订的练习估计模型与专家的一致性。

#### 7. Hintermann 等（2025）｜扫描训练干预

**§2.2 和表 1。** 研究者与教练共同设计四种小场比赛和四项专项练习，让进攻方向、传球选择或视觉线索在训练中发生变化。比赛涵盖控球、六个小球门攻防、过半场后改变进攻方向，以及从守门员发起进攻。专项练习以传接球为基础，通过移动、手势或队友口令增加判断要求。五周内每周安排 1–2 次专项训练，热身后练 30 分钟。教练按当日目标选内容，每次至少纳入一种比赛形式。研究团队先用另一支球队试跑练习，参与教练随后按次记录实际采用的练习和改动。 [论文 §2.2–2.3 和表 1](https://doi.org/10.3389/fspor.2025.1602099)

**补充手册实例。** 比赛 1 的手册写明 4v4 加三名中立球员，表 1 对中立球员使用了单数简写。一名场外中立球员接球时，另一人举起色锥。下一位接球者要在首次触球前报出颜色，报晚则交换球权。练习 3 的四人版本让中间球员跑向代表对手的锥桶。球员观察身后的左臂或右臂信号，调整接球位置并打开身体，再接第三人的传球并传给发信号的人。球员随后按传球路线轮换。 [补充材料下载包中的 Datasheet1.pdf，第 1、5 页](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12245709/supplementaryFiles)

**结果与边界。** 研究按球队分组，共纳入 36 名瑞士 U19 女足球员。4v4 测试把一次情境定义为从首次触球前 5 秒直到球员将球传出、带出或射出。每个情境的平均扫描次数从 0.88 增至 1.44（干预组），从 0.61 增至 0.92（对照组）。干预组前后变化的 p 值为 0.002，两组变化差异的交互检验 p 值为 0.203，后续动作成功率的时间效应 p 值为 0.074。因此，本研究能较明确支持的是干预组在小场测试中的前后变化，两组间的增幅差异仍有不确定性。 [论文 §2.3–2.5、表 2 和 §3.2](https://doi.org/10.3389/fspor.2025.1602099)

**对 Football EyeQ 的启发。** 检查练习是否交代了观察发生的时机、需要读取的线索，以及球员应据此改变的动作。教练应能从文字确定如何观察和判断训练目标是否达成。 [补充训练手册](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12245709/supplementaryFiles)

### 对 Football EyeQ 的综合结论

**模型自查能力和自我偏好需要各自的证据。** 让多种评审方案检查同一批练习，可以比较哪种方案的漏检更少。要测同一评审是否格外宽容，可以让它用固定的评分标准评审自己与其他模型生成的练习，隐去来源，并对照专家或规则确认的同类缺陷。分别报告两组错误放行的次数与比例。 [Pombal 等，§2.1](https://arxiv.org/html/2604.06996v3#S2.SS1) · [Panickssery 等，§2.5](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=5)

**预置缺陷与人工试评服务于不同阶段。** 用原版、单点缺陷版和等义改写版检查评审是否漏掉具体错误，或把正常措辞变化误当成缺陷。用少量练习和专家先对齐评分标准，再在独立留出的练习上检查模型与专家是否同判。记录每项的判定和理由，后续能追查问题来自规则定义、教案信息不足，还是评审漏掉了证据。 [Doddapaneni 等，§3.2–3.5](https://aclanthology.org/2024.emnlp-main.911.pdf#page=4) · [Shankar 等，§7.3.1](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf#page=9)

**扫描训练的标准应落实到一个决定。** 可以问专家，教练读完后能否指出球员观察的时机、相关线索，以及这些线索会如何影响下一步动作。例如接球前确认中立球员是否有空，再决定传给他、延迟传球或转向另一条路线。英超观察研究说明扫描频率随比赛情境变化，青训干预提供了设计线索的实例。具体练习的合理性由目标年龄、水平和目录标准共同决定。 [FIFA 课例](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php) · [Jordet 等](https://doi.org/10.3389/fpsyg.2020.553813) · [Hintermann 等](https://doi.org/10.3389/fspor.2025.1602099)

## English version

This document summarises the six papers and one FIFA coaching resource in the [Weeks 1–2 reading guide](Football_EyeQ_Weeks_1-2_Literature_Guide.md). It covers the specified sections, figures and tables, including Hintermann et al.'s supplementary playbook. The FIFA notes draw on the published setup, rules and coaching cues for the two activities.

### Week 1 · Self-evaluation bias and scanning in football

#### 1. Pombal, Rei, and Martins (2026) | Self-preference in criterion-by-criterion judging

**Measurement (§2.1).** For each judge and generator, the authors count how often the judge passes a criterion among cases where the reference marks that criterion as unmet. The harmful self-preference propensity (HSPP) ratio divides this incorrect-pass rate on the judge’s own output by its mean rate across generators from other model families. A ratio above 1 indicates that the judge lets more of its own failures through. The comparison accounts for how lenient the same judge is towards other generators. [Paper, §2.1](https://arxiv.org/html/2604.06996v3#S2.SS1)

**Results (§3 and Table 1).** IFEval checks instruction constraints programmatically. LiveCodeBench uses unit tests. GPT‑5 had **97%** rubric-level accuracy on LiveCodeBench, yet its incorrect-pass rate on its own output was **20.15 times** its average rate for other families (95% confidence interval 16.57–24.58). This was an extreme result. On IFEval, only two judges had ratios significantly above 1. Majority voting across five model families reduced bias on IFEval, with some bias persisting. Table 1 also includes HealthBench, which uses a model committee as the reference for those judgements. [Paper, §§2.5–3 and Table 1](https://arxiv.org/html/2604.06996v3#S3)

**Application to Football EyeQ.** Identify objectively checkable criteria, such as whether the stated player count equals the sum of players assigned to roles. Report the number of failures, the number passed incorrectly, and the rate by generator. If the comparison rate is zero, the ratio is undefined. Retain both counts and compare the absolute difference.

#### 2. Panickssery, Bowman, and Feng (2024) | Self-preference and position bias in summary judging

**Study and Figure 4 (§2.4).** The authors tested Llama 2, GPT‑3.5, and GPT‑4 on news summaries from XSum and CNN/DailyMail. The pairwise task asked which of two summaries was better. The individual task used a 1–5 rating that was normalised for comparison. Figure 4 pools results across both datasets. GPT‑4 showed pronounced pairwise self-preference. Llama 2 showed little difference across sources in individual scoring, while GPT‑4 and GPT‑3.5 still showed some self-preference. [Paper, Figure 4 and §2.4](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=4)

**Human comparison and order effects (§§2.5–2.6).** Twenty annotators made 900 pairwise quality judgements in total. Humans preferred GPT‑4 to GPT‑3.5 in **57%** of comparisons and to Llama 2 in **63%**. The human preference gaps were smaller than the self-preference observed among judges, especially for GPT‑4. Swapping the order reversed preferences in **25%, 58%, and 89%** of comparisons for GPT‑4, GPT‑3.5, and Llama 2, respectively. The authors averaged the confidence scores across the two orders. [Paper, §§2.5–2.6](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=5)

**Application to Football EyeQ.** When asking a judge to compare two drills, test both positions and record how often preferences flip. Have a domain expert assess the same drills to judge whether score differences reflect differences in quality. The paper studied news summaries, so the size of any preference in drill judging needs to be measured on drills.

#### 3. FIFA Training Centre (2026) | Christchurch United U12 coaching session

**Part 2, four-quadrant rondo.** A 20 × 20 m area is divided into four squares. In each square, two players keep possession against one defender, with two central neutral players available across the squares. The possession team scores by completing a sequence of passes, and the defender can score in a mini-goal after a turnover. Before receiving, players look for space and passing lanes and check whether a neutral player is available. A neutral player already involved in another square gives the receiver a reason to delay the pass or choose another option. [FIFA session, Part 2](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php#:~:text=Part%202%3A%20Four%2Dquadrant%20rondo)

**Part 4, 3v3 plus two neutral players.** The teams contest the central zone and try to move the ball from one end neutral to the other. When possession changes, the teams swap duties immediately. The coaching cues connect scanning and body orientation with width, depth and supporting angles. What players see can guide where they move or pass. [FIFA session, Part 4](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php#:~:text=Part%204%3A%203v3%20plus%202%20positional%20game)

**Football EyeQ application.** A written drill can make scanning checkable by specifying when a player looks, what cue they seek and which action depends on it. FIFA's written instructions and diagrams provide an example for discussing drill clarity with an expert.

#### 4. Jordet et al. (2020) | Defining and measuring scanning in matches

**Abstract and Methods → Variables → Scanning.** The researchers used video to examine 9,574 individual possessions from 27 players at one English Premier League club across 21 matches. Coders counted an active head movement that turned the face away from the ball as a scan, inferring the player was gathering information about teammates or opponents. They measured scans per second over up to 10 seconds of team possession before reception. If the team regained possession during that window, observation began at the regain. Set plays had a separate timing rule. [Abstract and scanning variables](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

**Findings and scope.** Central defenders and midfielders scanned more often, while forwards scanned least. Scans were less frequent under tight pressure. A model accounting for player differences and pass difficulty found a small positive association between scan frequency and pass completion. The video captures head movement, while the information the player obtained is inferred. The one-club design supports conclusions about association. [Results and discussion](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

**Football EyeQ application.** Define scanning in observable terms, then assess whether the drill makes it appropriate for the role, available space and defensive pressure. The study's 10-second window is a coding rule. A Football EyeQ rubric can focus on whether a drill gives players an opportunity to look at a useful moment.

### Week 2 · Planted flaws, human judgement and the scanning intervention

#### 5. Doddapaneni et al. (2024) | Using targeted edits to test judge blind spots

**Sections 3.2–3.5 and Table 2.** The benchmark starts with model-generated answers and contains 2,400 edited versions, including 516 edits designed to leave quality unchanged. Table 2 groups defects under long-form writing, factual accuracy, instruction following, and reasoning. Examples relevant to drill instructions include omitting important information, changing the order of steps, and altering numbers or units. GPT-4-Turbo produced targeted edits. Human reviewers compared each candidate defect with the original and checked whether it warranted a penalty. The controls combined changes identified by human reviewers with Gemini 1.5 Pro paraphrases, a sample of which was checked manually. [Paper §§3.2–3.5, Tables 1–2](https://aclanthology.org/2024.emnlp-main.911.pdf)

**Findings and scope.** In Table 3, GPT-4-Turbo's basic single-answer scoring with explanations left the score unchanged for 57% of instruction-following defect cases. In a separate reference-guided setup, 49% of these variants still received a perfect score. The two rates use different outcome definitions. The benchmark measures sensitivity to targeted edits. Naturally occurring errors in football drills require their own validation. [Paper §5, Table 3](https://aclanthology.org/2024.emnlp-main.911.pdf)

**Application to Football EyeQ.** Keep the expert-approved original, create a version that claims seven players for a 3v3 game with two neutrals, and create a wording-only rewrite that preserves the rules. Ask the judge to locate the player-count contradiction. Record detection on the defective version and false alarms on the two intact versions.

#### 6. Shankar et al. (2024) | Calibrating automated checks with human judgement

**Section 3 and Figure 2.** For a single prompt template, EvalGen lets users infer criteria, write them manually, or grade at least five responses first. It generates candidate Python checks or LLM grading prompts for each binary criterion. Users rate a sample of outputs as good or bad overall, and the system uses these grades to rank candidate checks. A good grade is assumed to imply that all criteria pass. A bad grade can reflect one or several problems, and users can add feedback to explain why. The report shows alignment by criterion and how often the selected checks catch human-rated bad outputs or wrongly fail human-rated good ones. [Paper §3, Figure 2](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

**Section 7.3.1.** The nine-person qualitative study observed two kinds of criteria drift. Participants wanted to add checks after seeing new failure types and sometimes reinterpreted existing criteria after seeing more examples. For instance, two wanted to accept cases where most extracted entities were proper nouns after initially requiring all of them to be proper nouns. Example-driven grading helped participants articulate their criteria. [Paper §6, §7.3.1](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

**Application to Football EyeQ.** Pilot the rubric with accepted, clearly flawed, and borderline drills, recording the expert's reasons by criterion. Use code to check field validity and expert-confirmed examples to anchor judgements such as whether a coach can follow the instructions. Freeze the rubric after the pilot. Estimate model–expert agreement on drills that were held back from rubric development.

#### 7. Hintermann et al. (2025) | Training scanning in youth football

**§2.2 and Table 1.** Researchers and coaches designed four small-sided games and four exercises with changing directions, passing options or visual cues. The games cover possession, play towards six mini-goals, changes of direction after crossing halfway, and build-up from the goalkeeper. The exercises add movement, gestures or verbal cues to passing tasks. Over five weeks, teams trained scanning once or twice a week in a 30-minute block after the warm-up. Coaches chose activities to suit the session and included at least one game format each time. A separate team helped pilot the activities, and participating coaches logged what they ran and any modifications. [Paper, §§2.2–2.3 and Table 1](https://doi.org/10.3389/fspor.2025.1602099)

**Examples from the playbook.** The Game 1 instructions specify 4v4 with three neutral players, while Table 1 uses the singular. When one outside neutral receives the ball, another raises a coloured cone. The next receiver calls the colour before their first touch. A late call costs their team possession. In the four-player version of Exercise 3, the central player approaches a cone representing an opponent, checks the arm signal from behind, and adjusts their position and body orientation. They receive from a third player and pass to the signaller. Players then follow their passes to rotate. [Datasheet1.pdf, pp. 1 and 5, in the supplementary download](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12245709/supplementaryFiles)

**Results and scope.** The study assigned 36 Swiss U19 female players by team. In the 4v4 tests, a situation ran from five seconds before first contact until the player released the ball for the next action. Mean scans per situation rose from 0.88 to 1.44 in the intervention group and from 0.61 to 0.92 in the control group. The intervention group's pre–post change had p = 0.002. The group-by-time interaction had p = 0.203, and the time effect on successful follow-up actions had p = 0.074. The within-group change was clearer than any difference between the groups in how much they improved. [Paper, §§2.3–2.5, Table 2 and §3.2](https://doi.org/10.3389/fspor.2025.1602099)

**For Football EyeQ.** Check whether the drill explains when to scan, what cue to detect, and how that cue changes what the player does. The description should let a coach recognise when players meet the training objective. [Intervention playbook](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12245709/supplementaryFiles)

### Implications for Football EyeQ

**Self-checking performance and self-preference call for different evidence.** Send the same set of drills through several checks to see which misses fewer defects. To measure whether a judge is especially lenient towards its own output, have it assess drills from itself and other generators with a fixed rubric and hidden source labels. Use the same types of flaws confirmed by an expert or by code, then report incorrect-pass counts and rates for each source group. [Pombal et al., §2.1](https://arxiv.org/html/2604.06996v3#S2.SS1) · [Panickssery et al., §2.5](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf#page=5)

**Planted flaws and expert pilots serve different stages.** An original drill, a copy with one targeted flaw, and a meaning-preserving rewrite reveal whether the judge misses the flaw or flags a harmless wording change. Align the rubric with an expert on a small pilot set, then measure model–expert agreement on a separate set. Record verdicts and reasons by criterion so that disagreements can be traced to the rule, gaps in the drill description, or evidence the judge missed. [Doddapaneni et al., §§3.2–3.5](https://aclanthology.org/2024.emnlp-main.911.pdf#page=4) · [Shankar et al., §7.3.1](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf#page=9)

**A scanning criterion should connect observation to a decision.** Ask whether a coach can see from the drill when the player looks, which cue matters and which actions are available. For example, a receiver checks a neutral player's availability and decides whether to pass, wait or use another lane. Elite match observations show that scanning varies by context, and the youth intervention supplies examples of how to design changing cues. The intended age and ability range and the catalogue requirements will inform whether a drill is suitable. [FIFA session](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php) · [Jordet et al.](https://doi.org/10.3389/fpsyg.2020.553813) · [Hintermann et al.](https://doi.org/10.3389/fspor.2025.1602099)

## 参考文献和原文 | References and source texts

1. Pombal, J., Rei, R., & Martins, A. F. T. (2026). *Self-preference bias in rubric-based evaluation of large language models*. COLM 2026. [arXiv 全文 v3 / Full text v3](https://arxiv.org/html/2604.06996v3) · [arXiv DOI](https://doi.org/10.48550/arXiv.2604.06996)
2. Panickssery, A., Bowman, S. R., & Feng, S. (2024). *LLM evaluators recognize and favor their own generations*. Advances in Neural Information Processing Systems, 37. [NeurIPS 论文 / Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/079017-2197)
3. FIFA. (2026, 31 March). *Christchurch United FC: Scan to play forward*. FIFA Training Centre. [教练课例 / Coaching session](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php)
4. Jordet, G., Aksum, K. M., Pedersen, D. N., Walvekar, A., Trivedi, A., McCall, A., Ivarsson, A., & Priestley, D. (2020). *Scanning, contextual factors, and association with performance in English Premier League footballers: An investigation across a season*. Frontiers in Psychology, 11, 553813. [DOI](https://doi.org/10.3389/fpsyg.2020.553813)
5. Doddapaneni, S., Khan, M. S. U. R., Verma, S., & Khapra, M. M. (2024). *Finding blind spots in evaluator LLMs with interpretable checklists*. Proceedings of EMNLP 2024, 16279–16309. [DOI](https://doi.org/10.18653/v1/2024.emnlp-main.911)
6. Shankar, S., Zamfirescu-Pereira, J. D., Hartmann, B., Parameswaran, A. G., & Arawjo, I. (2024). *Who validates the validators? Aligning LLM-assisted evaluation of LLM outputs with human preferences*. Proceedings of UIST 2024, Article 131. [DOI](https://doi.org/10.1145/3654777.3676450)
7. Hintermann, M., Romann, M., Born, D.-P., Taube, W., & Fuchslocher, J. (2025). *“Heads Up Girls!” a training intervention to improve scanning behavior in youth female football*. Frontiers in Sports and Active Living, 7, 1602099. [DOI](https://doi.org/10.3389/fspor.2025.1602099)

**整理方法 / Preparation.** 使用 K-Dense Scientific Agent Skills 的 `literature-review` 技能核对指定章节、表图和补充材料并归纳证据。 The `literature-review` skill guided checks against the selected sections, figures, tables and supplement, and the synthesis. [Kassis et al. (2026), *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents*](https://doi.org/10.48550/arXiv.2609.00065)
