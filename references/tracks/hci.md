# HCI(CHI、CSCW、UIST):主线、主图、图注、表格

依据 14 篇(看过页面,为 arXiv 版):系统 8、定量 3、定性或混合 3。

## 一、主线按论文类型走

| 类型 | 主线怎么串 |
|---|---|
| 系统 | 引言给一个小例子并指向图 → 设计目标编号 → 系统章开头用一个具名人物走一遍使用过程 → 评估换真实参与者 |
| 定量 | 引言列研究问题 → 方法写假设 H1 到 Hn → 结果小节标题写 "H 几 + 一句结论 + 是否支持" → 每个研究末尾小结 |
| 定性 | 一句问题加几个并列主题;结果和讨论按同一组主题分节,用一张对照表收口 |

- 具名人物多放在系统章开头,到评估部分换成参与者编号和原话。
- 全文真正贯穿的常是任务或对象(一个社区、一类教材插图),人物只出场一次。
- 定性论文可以用一句参与者原话做标题,结果里让它原样出现。

## 二、首页图

系统论文多在前两页放图;定量论文多在第 2 页或更后;定性论文常到第 7 页以后,第一张图只是流程或素材截图。双栏论文的图 1 用通栏,高约四分之一到三分之一页。首页图大多只演示本系统能做什么,很少和别的方法比。

两个角色,两半(AACessTalk、Amuse):

```
+------------------------------+------------------------------+
| **Role A: plain subtitle**   | **Role B: plain subtitle**   |
| [interface screenshot A]     | [interface screenshot B]     |
+------------------------------+------------------------------+
|  line drawing: who uses it, where, on what device           |
+-------------------------------------------------------------+
```

两半分别对应引言里介绍系统那段的两句话。

时间轴对比(WorldScribe):

```
             (a) user state 1              (b) user state 2
model 1    [text] [late, struck out] ...
model 2    [text] ...
ours       [right level of detail ] ...   <- last row
```

列是连续画面,格子里放模型实际输出的原文,横杠长度表示延迟。

四步横排(Cura):每列一个大写小标题、一个图标图形、一两句白话、一个圆圈编号。图注后面按 (1) 到 (4) 复述。

## 三、界面图

- 整屏截图上打圈号或字母,图注逐个解释。
- 三栏 (A)(B)(C) 并排,每栏顶上彩色小标题写阶段名。
- 单栏三连帧:用户做什么,系统生成什么,用户再操作。
- 手机屏三张并排。

```
Figure 1: [System] turns [input] into [output] that [users] can [do]. It consists of [A] (Left) and [B] (Right). In [A], users can ... [B] allows users to ...
Figure 3: Overview of [feature]. (A) Initial interface: users can ... (B) [Stage]: upon clicking [button], [system] ... (C) ...
Figure 5: [Feature] for [object]. 1) The user ... 2) The system ... 3) The user ...
```

图 1 图注偏长,常超过 40 词,写读图顺序。

## 四、结果图注和表

结果的图注和表注可以先给结论:

```
Figure 7: (a) [Measure] in study N. In [condition] we find no difference ... We find that [treatment] reduces [measure] in [condition].
Table 1: Results from study N. We find that [1]; [2]; and [3]. This supports our hypothesis that ...
Table 2: [System] outperforms baselines in [..], as indicated by [metric]. ↓ means lower is better. [Abbreviations].
```

表以三线表为主,多放页顶通栏,字号小于正文,突出本文用加粗或浅底色行。表注在上在下都有。

三种常用表:

相关工作对照:

```
Category      System        cap. 1   cap. 2   cap. 3
prior A       x                v
prior B       y                         v
**Ours**      **ours**         v        v        v
```

假设检验总表:

```
Hypothesis: measure   Cond A M(SD)   Cond B M(SD)   Result
H1: ...  (F, p)           ..             ..         A > B *
H2: ...                   ..             ..         -
```

发现和建议对照(放讨论节收口):

```
Feature | Effect on the problem | Why | Recommendations
```

另外常有参与者信息表、编码本表(类别、定义、例子、次数)。
