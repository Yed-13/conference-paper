# IJCAI 与多媒体:主线、主图、图注、表格

依据 8 篇 IJCAI 和 7 篇多媒体论文(看过页面,均为双栏)。AAAI 没有看页面。

## 一、IJCAI

主线靠文字讲逻辑:问题设定 → 现有方法的一两个具体缺陷 → "本文做两件事" → 正文按这两件事分节。

- 整体框架大图很少见。图小,出现得晚,多在第 3 页以后。
- 图 1 常是一个玩具例子或反例,只在读者需要看一眼时出现。理论稿用编号的 Example 1、2 代替场景。
- 图 1 多为单栏。全文图表通常 3 到 5 个。
- 引言很少分条列贡献,多是一段话,或段首加粗 "Contribution."。
- 理论论文可以在第 2 页放一张"规则 × 性质"总表,自己的结果标蓝,引来的结果加 † ‡,它的作用相当于主图。
- 表注在表下方。

```
Table 1: Properties satisfied by each rule. Our results are in blue; † and ‡ mark results from prior work.
Figure 2: A counterexample with [n] [agents]. [What the reader should notice].
```

实验型 IJCAI 论文可以走另一条路:困境 → 两个难点 → 两个模块 → 三条贡献 → 通栏大结果表。

## 二、多媒体

主线是 2 到 3 个具体难点或关系,每个对应一个模块和一组消融。前两页就给图,多为单栏小图,放右栏摘要下面或第 2 页栏顶。

对照型主图(Blueprint),通栏,约三分之一页,一张图讲完问题:

```
+--------------------+---------------------------+---------------------------+
| input: question    | baseline, turn by turn    | ours, step by step        |
| and image          |  ... wrong word in red    |  ... right answer green   |
|                    |  [failure type 1]         |                           |
|                    |  [failure type 2]         |                           |
+--------------------+---------------------------+---------------------------+
```

失败类型的标签和引言里两个难点的名字完全一致。

动机型单栏图(Cal-SFDA):上半是"改前 → 大箭头 → 改后"两张小坐标图,下面一条横带列 3 个打勾的好处,正好是 3 条贡献。

问题示意单栏图:(a)(b) 两个面板各画一种难样本,配真实小图和特征空间散点。

图注:

```
Figure 1: The main motivation of [method]. Doing X brings Y and Z.
Figure 1: Comparison of [baseline] and [ours] on [dataset]. [Ours] mitigates [failure 1] and [failure 2] by [mechanism].
```

表格:三线表加两层表头,指标名带箭头;最优加粗,次优下划线;自己的行上浅底色;通栏结果表缩小字号。
