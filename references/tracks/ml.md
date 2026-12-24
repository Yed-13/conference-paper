# ML 会议(NeurIPS、ICML、ICLR):主线、主图、图注、表格

依据 15 篇主赛道 oral 和 16 篇语言模型论文(看过页面,多为 arXiv 版)。

## 一、主线

ML 论文很少靠一个生活场景讲到底,靠的是一个问题、一个名词或一个试验任务。

| 类型 | 贯穿物 | 例子 |
|---|---|---|
| 方法 | 现有做法缺几样,就有几个模块,实验按缺口回收 | PlayerOne(世界模型) |
| 理论 | 一个矛盾:按理论应当 X,实际是 Y;提假设,逐例预测,最后解释一个已知毛病 | An analytic theory of creativity in convolutional diffusion models |
| 实证 | 一个判断,每节回答一问,图的画法始终一致 | Training on the Test Task Confounds Evaluation and Emergence |
| 评测框架 | 现有做法三个毛病,各对应一条要求,编号从图 1 用到结论 | ValUES(ICLR 2024) |
| 机理分析 | 造一个名词,干预验证,性质编号当小节标题 | Retrieval Head、Strategy Coopetition |
| Agent、应用 | 一个人人懂的小场景进图 1,后面的任务图和结果样例继续用 | Activation Oracles |

语言类论文的常见组合:图 1 放现象或结果,图 2 或图 3 放方法。

## 二、主图

- 位置:前两页。单栏模板多占满版心宽度,高约四分之一页。占半页以上的图 1 很少。
- 大图可以放后面:任务总表、结果加样例的大图常占半页到三分之二页。

方法图,旧法对新法(Representation Entanglement for Generation):

```
+------------------+------------------+------------------+
| (a) old training | (c) our training | (e) convergence  |
+------------------+------------------+   curves, with   |
| (b) old sampling | (d) our sampling |   speed-up label |
+------------------+------------------+------------------+
```

新增模块和曲线用同一种颜色。图注按 (a) 到 (e) 走,最后给数字。

实证图,现象与修正后 2×2(Training on the Test Task):

```
              benchmark A          benchmark B
problem    [ effect present ]   [ effect present ]    <- one-line finding as title
fixed      [ effect gone    ]   [ effect gone    ]    <- one-line finding as title
```

两组固定两种颜色,后面的图继续用。每个子图框里写效应量。

框架图,三个虚线框(ValUES):三条要求各一框,框名带编号,中间框里再画步骤,底部一条图标图例。同一套编号用到方法节和结论。

分阶段流程图(ExComm、CRV):三到四列,列顶写 Stage 1/2/3,本文模块一个一种底色,模块名和方法小节名一致,给一个具体输入输出(如 3+5=8)。

前后对比当图 1(Cut Cross-Entropy、Retrieval Head):(a) 现状,(b) 本文或干预之后,同一坐标同一图例,关键数字写进子图标题。

好坏对照例子(LoongRL、MomaGraph):左右两块是有无本文方法,放真实输出原文,末尾打勾打叉,错处用红字写明。字会很小,只留能看出差别的几行。

## 三、图注

- 首句说"这是什么",常加粗当小标题。图 1 图注直接给结论的很少。
- 之后按 Left / Middle / Right 或 (a)(b)(c) 逐块讲,每块一两句。
- 后面的结果图常用结论句开头。

| 类型 | 骨架 |
|---|---|
| 框架图 | **[Method] overview.** [Problem in one sentence]. [Module A] does X. [Module B] does Y. |
| 任务总表 | **Training and evaluation tasks.** Left: ... Right: ... Across panels, blue is ... [Key difference]. |
| 曲线图 | x-axis is ..., y-axis is ..., solid lines are means, shaded areas are standard deviations. |
| 结论型 | **[Finding].** [What each line or bar is]. [In how many settings it holds]. |

## 四、表格

和 ACL 相反,表注多放在表上方。

```
Table 1: **[Short title].** [Dataset, resolution, number of runs]. Arrows mark the better direction.

Category     Method          Metric A (up)   Metric B (down)
------------------------------------------------------------
Baselines    x                    ..               ..
             y                    ..               ..
------------------------------------------------------------
Ours         variant 1            ..               ..
             full               **..**           **..**
------------------------------------------------------------
Oracle       upper bound          ..               ..
```

- 只用横线,基线、本文各档、上限之间分组。
- 最优加粗,次优下划线;只给均值列或本文行上浅底色。
- 表头标 ↑↓。多数据集用两层表头。
- 字号明显小于正文。两张窄表可以并排。
- 效率论文的结果表带参数量、显存、时间列。
- 理论论文可以零图零表,靠定理和算法框。
