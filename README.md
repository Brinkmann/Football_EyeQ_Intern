# Football EyeQ · Can AI Check Its Own Work?

Can an AI that writes a football scanning drill spot the problems that would stop a coach from running it? This project compares the generator’s first self-check with an independent review of the same draft. A separate blind test measures whether reviewers can detect specific problems confirmed by a coach.

AI 能发现自己编写的足球扫描训练教案中影响实际训练的问题吗？例如，球员能否不观察身后情况就得分？本项目比较 AI 自检与独立评审对同一份初稿的判断，并通过盲测检验评审者能否识别教练确认的问题。

**[Current evaluation / 当前测试](<03 Drill Evaluation/02 Self-Check vs Independent Review/README.md>)** · [Coach review / 教练评阅](<03 Drill Evaluation/02 Self-Check vs Independent Review/02 Coach Review/Oliver Review Pack.md>) · [Run log / 进度记录](<03 Drill Evaluation/02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md>)

## Progress / 项目进展

### Blind-Side Gate · 首轮试评

Three independent written reviews of the same drill found **15 distinct issues in V0, 5 in V1 and 1 in V2**. V2 still received **Revise** because no permitted `decisionTheme` tag described the choice of pass target. The catalogue comparison (C3) remained open.

The AI estimated a 41–53 second briefing using a shortened script. Oliver judged that a parent coach could not explain the restart rules and seven-player rotation in under a minute. The briefing has yet to be timed on the pitch.

同一份教案的 V0、V1 和 V2 在三轮独立书面评审中分别发现 **15、5、1 个问题**。现有决策主题标签无法准确描述传球目标的选择，V2 仍需修改，与既有教案的比对（C3）也尚未完成。

AI 根据简化讲稿估算，开场讲解需要 41–53 秒。Oliver 认为，家长教练很难在一分钟内讲清如何重新开始和七人轮换。这一分歧尚未通过现场计时验证。

[Pilot report / 试评报告](<03 Drill Evaluation/Blind-Side Gate Pilot Report.md>) · [Review records and coach feedback / 评审记录与教练反馈](<03 Drill Evaluation/01 Pilot - Blind-Side Gate/03 Review Records/Pilot Run Record.md>)

### Self-check vs independent review · 自检与独立评审

**14 December 2026** · Ten candidate texts await coach review. The test versions have yet to be finalised. No formal results have been recorded.

截至 2026 年 12 月 14 日，已准备 10 份盲测候选教案，待教练确认后固定测试版本。尚无正式评审结果。

| Test design | 测试设计 |
| --- | --- |
| **Self-check comparison** · Compare the first reports from the original chat and a fresh independent chat using the same unedited draft and review prompt. | **自检对照** · 对新生成、未经修改的教案，使用统一提示词在原对话中自检，并在新对话中独立评审。比较两份首次报告中的发现、漏报和误报。 |
| **Blind test** · Use three base drills, five single-fault variants and two multi-fault variants. Count detections for each coach-confirmed issue. | **盲测** · 准备了 3 份基础教案、5 份单问题变体和 2 份多问题变体。按每个经教练确认的问题统计检出情况。 |

For each blind review, supply only the assigned drill, the shared prompt and the permitted references. 盲评时只提供指定的单份教案、统一提示词和允许使用的参考资料，避免评审者看到教练反馈、关联版本和其他报告。

[Test protocol / 测试方案](<03 Drill Evaluation/02 Self-Check vs Independent Review/Test Protocol.md>) · [Review prompt / 评审提示词](<03 Drill Evaluation/02 Self-Check vs Independent Review/Review Prompt.md>) · [Review and revision workflow / 评审与修订流程](<03 Drill Evaluation/Football EyeQ Drill Review and Revision Workflow.md>)

## Repository guide / 目录导航

| Folder | Contents |
| --- | --- |
| [01 Project Overview](<01 Project Overview>) | Project proposal · 项目提案与研究目标 |
| [02 Research and References](<02 Research and References>) | Literature, generation standards, previous reports and the [drill catalogue](<02 Research and References/Website Drill Catalogue/README.md>) · 文献、生成规范、往届报告和教案目录 |
| [03 Drill Evaluation](<03 Drill Evaluation>) | Research questions, test plans, drill versions, reviews and progress · 项目主题、测试方案、教案版本、评审和进展记录 |
| [04 Meetings and Journal](<04 Meetings and Journal>) | Meeting notes and project journal · 会议记录与项目日志 |
