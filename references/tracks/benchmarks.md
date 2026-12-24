# 数据集与基准论文:主线、主图、图注、表格

依据 6 篇(看过页面,均为单栏版式)。样本小,当作常见样子,不当比例。

## 一、主线

基准论文不靠一个故事场景。顺序是:现有评测缺什么 → 我们要满足哪几条 → 规模数字 → 模型做得多差、差在哪。

把缺口拆成 2 到 5 条,后面一直用同一组词:

1. 引言写出"一个好的评测应当有 A、B、C、D",指出现有工作没有全做到。
2. 表 1:行是已有基准,列是 A 到 D,打勾打叉,我们在最后一行全勾。
3. 图 1 的区块标签用同样的词。
4. 构建节按 A 到 D 写几个要点。
5. 分析节小标题写成结论句,或按研究问题编号排。

AgentBoard 的原则名就是对比表的列名。MedCalc 的 3 项能力原样变成错误分析的 3 类。

## 二、主图和页面

- 尽早给出真实数据长什么样,这 6 篇都在正文前 6 页内给了样例。
- 图 1 多在第 2 页,内容是数据实例、任务格式或系统总览。
- 和已有基准的对比表常在第 3 页就出现。
- 数据统计放正文。构建流程图并不常见。

两类任务的实例图(MedCalc、CoralVQA),通栏,约四分之一页:

```
+-----------------------------+-----------------------------+
|          Task type A        |          Task type B        |
| [ input material          ] | [ input material          ] |
| [ question                ] | [ question                ] |
| [ explanation             ] | [ explanation             ] |
| [ answer                  ] | [ answer                  ] |
+-----------------------------+-----------------------------+
```

框头按字段上色,两列同色同位置,关键术语标红,长文本用 [...] 截断。

类别很多时:4×4 网格,每格放类别名、图、问题、答案,两种边框色分两大组,引言直接点名某一格当例子。

## 三、图注和表注

```
Figure 1: Illustration of [object]. [Units] are grouped by [rule]. Each unit contains X ([role]), Y ([role]) and Z ([role]).
Figure 2: An example. A is shown in red and B in blue. The correct answer is [..].
Table 1: [Ours] differs from related benchmarks in [properties]. Footnotes explain individual crosses.
Table 2: [Task and setting]. Best is in bold, second best is underlined.
```

表注多在表上方。总表或结果表的表注里常直接写一句结论。

## 四、结果表

```
                      Domain A              Domain B
Model            Acc (up)  Steps       Acc (up)  Steps
------------------------------------------------------
  7B-scale (block)
  base ...
  tuned ...
------------------------------------------------------
  70B-scale
  ...
```

- 三线表加两层表头,指标名带箭头。
- 行太多时按模型规模分块,块内用虚线分开基座模型。
- 模型分类别时给模型名铺浅色底,在表注里给色例。
- 最优加粗,次优下划线。大表字号明显缩小。
