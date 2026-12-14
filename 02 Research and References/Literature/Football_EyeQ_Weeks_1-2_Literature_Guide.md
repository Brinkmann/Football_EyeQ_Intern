# Football EyeQ Week 1–2 文献阅读指南 | Weeks 1–2 Literature Guide

[中文版](#中文版) · [English version](#english-version)

## 中文版

Football EyeQ 的实习提案要验证 AI 能否可靠地评审自己生成的足球扫描练习。前两周的工作是了解自评偏差，并准备和足球领域专家一起制定评分标准。这份指南涵盖前期选定的七项公开来源，包括六篇学术论文和一份教练课例。**精读优先选 Pombal 等与 Doddapaneni 等**，前者帮助定义自评偏差，后者帮助设计预置缺陷测试。 [Football EyeQ 实习提案](<../../01 Project Overview/Football EyeQ Can AI Check Its Own Work - Trustworthy Self-Assessment of AI-Generated Content.docx>)

### Week 1 · AI 自评偏差与足球扫描

**1. Pombal、Rei 与 Martins（COLM 2026）**。读 §2.1、§3 和表 1。作者让大语言模型（LLM）逐条判断输出是否符合评分标准，并用可由程序验证的结果作为参照。在部分模型和任务中，评审更容易把自己生成的、实际未达标的内容判为通过。项目可以借用「已知未达标项被错误放行的比例」检验这一现象。论文中的指令遵循和代码任务提供了测量方法，足球练习需要自己的验证样本。 [Self-Preference Bias in Rubric-Based Evaluation of Large Language Models](https://arxiv.org/html/2604.06996v3)

**2. Panickssery、Bowman 与 Feng（NeurIPS 2024）**。读 §2.4–2.6 和图 4。作者在两个摘要数据集上比较成对评审、单篇评分和人类对摘要的偏好。部分模型确实偏好自己的摘要，偏好程度随模型和评审方式变化。项目如果要测自我偏好，可以让两位模型评审分别评估两个模型生成的练习，并依据同一套专家标注或已知缺陷对照。这样能检查某位评审对自己生成的内容是否格外宽松。 [LLM Evaluators Recognize and Favor Their Own Generations](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf)

**3. FIFA Training Centre（2026，教练课例）**。看新西兰基督城联队 U12 课例的 Part 2（四区抢圈）和 Part 4（3v3 加两名中立球员）。课例展示了如何说明场地布置、球员角色、传球目标及教练提示。四区抢圈尤其适合观察球员如何根据队友的位置和可用空间决定是否传球。这个实例可帮助你把「训练扫描」写成可观察的行为，也可作为和专家讨论教案清晰度的样例。 [Christchurch United FC: Scan to play forward](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php)

**4. Jordet 等（2020，足球研究补读）**。读摘要和 Methods → Variables → Scanning。研究者在英超一家俱乐部的 27 名球员、21 场比赛中，将扫描定义为球员主动转头、短暂把视线从球移开，以获取下一步处理球所需的信息。扫描频率与传球完成率有小幅正相关，且会随位置和对手压力变化。项目可借其操作性定义描述训练目标，比赛观察数据能支持的是关联。 [Scanning, Contextual Factors, and Association With Performance in English Premier League Footballers: An Investigation Across a Season](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

### Week 2 · 测试评审与起草评分标准

**5. Doddapaneni 等（EMNLP 2024）**。读 §3.2–3.5 和表 2。研究者在原始答案中植入指定类型的错误，由人工复核改动。他们还加入了仅改变表达、原有质量保持不变的对照。项目可以从一条专家认可的练习出发，保留原版，再制作只改一处的缺陷版，例如让声明的参与人数与角色分配矛盾。分别考察评审是否指出了目标缺陷，以及是否在原版上误报。 [Finding Blind Spots in Evaluator LLMs with Interpretable Checklists](https://aclanthology.org/2024.emnlp-main.911/)

**6. Shankar 等（UIST 2024）**。读 §3 和 §7.3.1。EvalGen 用人工评过的一批输出，筛选与人工判断更一致的代码检查和模型评审提示词。研究还发现，评审者在看过真实样例后往往会细化对标准的理解。项目可以先请领域专家试评几条练习，记录分歧并修订准则，再锁定用于正式比较的版本。诸如必填字段和标签值是否合法，可以在拿到模板后转成明确的规则。 [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

**7. Hintermann 等（2025，练习设计补读）**。读 §2.2、表 1 和补充材料 Data Sheet 1。研究对青少年女足球队开展五周准实验，公开了四种小场比赛和四项专项练习。训练组每个比赛情境的平均扫描次数增加，但表 2 中组别与时间的交互未达统计显著。优先从附录学习怎么设置视觉线索、小场对抗和练习难度。 [“Heads Up Girls!” a training intervention to improve scanning behavior in youth female football](https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2025.1602099/full)

### 带去和导师讨论的内容

- **Week 1 结束时**，写一页笔记，记下什么是自我偏好、怎样用已知缺陷测漏检，以及足球扫描练习应写清的观察时机、信息和下一步动作。
- **Week 2 结束时**，准备一页评分标准草案，覆盖能否在球场开展、与已有练习是否有实质差异、教练能否照着执行、标签是否正确。把每项写成评审可回答的问题，例如「教练能否从描述中确定各角色的人数、站位和轮换方式？」
- **第一次对接**，向导师索取目录模板、六类标签定义和几条已通过的练习。请领域专家确认哪些缺陷必须判为不通过、只改人数或场地是否算不同练习，以及目标年龄和水平。评分标准定稿前保留这些待确认项。

后续试验可按提案先测同一模型直接自查的表现，再让加入评分标准或更换评审模型的方案检查同一批练习。记录**预置缺陷检出率**（检出的目标缺陷数 ÷ 植入的目标缺陷数）、**合格样本误报率**（被误标为有缺陷的合格样本数 ÷ 合格样本数），以及**模型与专家的一致率**（在同一批样本上判定相同的次数 ÷ 可比较的判定总次数）。保留具体分歧案例，便于解释模型容易漏掉哪些问题。 [预置缺陷测试设计](https://aclanthology.org/2024.emnlp-main.911/) · [人工判断校准](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

## English version

The Football EyeQ internship asks whether AI can reliably assess football scanning drills it generated. Weeks 1–2 focus on self-evaluation bias and preparation for agreeing on a rubric with a football domain expert. This guide covers the seven sources selected for the initial reading list, comprising six academic papers and one coaching resource. **Prioritise Pombal et al. and Doddapaneni et al.** The former helps define what to measure in self-evaluation, and the latter informs the design of a planted-flaw test. [Football EyeQ internship proposal](<../../01 Project Overview/Football EyeQ Can AI Check Its Own Work - Trustworthy Self-Assessment of AI-Generated Content.docx>)

### Week 1 · Self-evaluation bias and football scanning

**1. Pombal, Rei, and Martins (COLM 2026).** Read §2.1, §3, and Table 1. The authors ask large language model (LLM) judges to assess individual rubric criteria and use programmatically verifiable results as a reference. In some model and task combinations, judges are more likely to pass an unmet criterion when they generated the output. Football EyeQ can measure the share of known failures that a judge incorrectly passes. The paper provides a measurement design from instruction-following and coding tasks. The drill catalogue needs its own validation examples. [Self-Preference Bias in Rubric-Based Evaluation of Large Language Models](https://arxiv.org/html/2604.06996v3)

**2. Panickssery, Bowman, and Feng (NeurIPS 2024).** Read §§2.4–2.6 and Figure 4. Across two summarisation datasets, the authors examine pairwise judgements, individual scores, and human preferences. Some models favour their own summaries, with the effect varying across models and evaluation formats. To probe self-preference in Football EyeQ, two judges could each review drills from both generators using the same expert labels or known flaws as a reference. This allows you to check whether a judge is especially lenient towards its own output. [LLM Evaluators Recognize and Favor Their Own Generations](https://proceedings.neurips.cc/paper_files/paper/2024/file/7f1f0218e45f5414c79c0679633e47bc-Paper-Conference.pdf)

**3. FIFA Training Centre (2026, coaching resource).** Look at Part 2 (four-quadrant rondo) and Part 4 (3v3 plus two neutral players) of the Christchurch United U12 session. The session shows how to communicate the setup, player roles, passing objectives, and coaching cues. In the rondo, look at how players use the positions of teammates and available space to decide whether to make a pass. Use it as an example of how to describe observable scanning behaviour and discuss the clarity of a written drill with an expert. [Christchurch United FC: Scan to play forward](https://www.fifatrainingcentre.com/en/practice/grassroots/global-grassroots-insights/christchurch-united.php)

**4. Jordet et al. (2020, football research background).** Read the abstract and Methods → Variables → Scanning. The study observes 27 players from one English Premier League club across 21 matches. It defines a scan as actively turning the head away from the ball to gather information for the next action. Scanning frequency has a small positive association with pass completion and varies with factors such as position and opposition pressure. The operational definition can inform a training objective, and the match data support an association. [Scanning, Contextual Factors, and Association With Performance in English Premier League Footballers: An Investigation Across a Season](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.553813/full)

### Week 2 · Testing the judge and drafting the rubric

**5. Doddapaneni et al. (EMNLP 2024).** Read §§3.2–3.5 and Table 2. The authors introduce specific error types into original answers, check the changes manually, and include controls that vary wording while preserving quality. Football EyeQ could retain an expert-approved drill and plant one flaw in a copy, such as a participant count that conflicts with the listed roles. Check whether the judge identifies the intended flaw and whether it raises a false alarm on the intact version. [Finding Blind Spots in Evaluator LLMs with Interpretable Checklists](https://aclanthology.org/2024.emnlp-main.911/)

**6. Shankar et al. (UIST 2024).** Read §§3 and 7.3.1. EvalGen uses human-rated outputs to select code checks and LLM grading prompts that better align with human judgements. The study also finds that seeing real examples leads evaluators to refine their criteria. Pilot the rubric with a domain expert on a few drills, record disagreements, and freeze a version for the formal comparison. Once the catalogue template is available, required fields and allowed tag values can become explicit rules. [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

**7. Hintermann et al. (2025, drill design background).** Read §2.2, Table 1, and Supplementary Data Sheet 1. This five-week quasi-experimental study with youth female football teams documents four small-sided games and four dedicated exercises. The mean number of scans per game situation increased within the intervention group, but the group-by-time interaction in Table 2 did not reach statistical significance. The training materials show how to vary visual cues, opposition, and the difficulty of a drill. [“Heads Up Girls!” a training intervention to improve scanning behavior in youth female football](https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2025.1602099/full)

### What to take to the mentor meeting

- **By the end of Week 1**, write one page on what self-preference is, how a known-flaw test reveals misses, and what a scanning drill should specify about when to look, what to look for, and how the information guides the next action.
- **By the end of Week 2**, draft a one-page rubric covering on-pitch feasibility, meaningful differences from existing drills, clarity for a coach, and tag accuracy. Phrase each criterion as a question a reviewer can answer, such as “Can a coach determine the number of players, their starting positions, and how they rotate?”


- **At the first meeting**, ask the mentor for the catalogue template, the definitions for the six tag types, and a few accepted drills. Confirm with the domain expert which flaws require automatic rejection, whether changing player numbers or pitch dimensions alone creates a distinct drill, and the intended age and ability range. Keep these items open until the rubric is agreed.

For the later experiment, follow the proposal's baseline of having the same model check its own work, then test a rubric-based check or a different judge on the same drills. Record the **planted-flaw detection rate** (intended flaws detected ÷ flaws planted), **false-alarm rate on intact examples** (intact examples incorrectly flagged ÷ intact examples), and **model–expert agreement** (matching judgements ÷ comparable judgements on the same examples). Retain specific disagreements to explain which problems the judge tends to miss. [Planted-flaw testing](https://aclanthology.org/2024.emnlp-main.911/) · [Calibration against human judgements](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)

## 整理方法 | Preparation method

使用 Scientific Agent Skills 的 `literature-review` 技能，按主题归纳已选来源并核对原文。 The guide uses the `literature-review` skill from Scientific Agent Skills to synthesise the selected sources by theme and check claims against the originals. [Kassis et al. (2026), *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents*](https://arxiv.org/abs/2609.00065)
