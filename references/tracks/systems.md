# 系统会议(OSDI、SOSP、NSDI、ATC):主线、主图、图注、表格

依据 14 篇(看过页面)。

## 一、主线

先说现有机制在哪个具体场景下失效,给一个数得出来的代价(切换 6 次对 2 次,日志占 76% 带宽,冷启动多等 2 秒),再给办法。这个场景后面还要回来:设计节用它走一遍,评测节在它上面复测。

做法:

- CausalSim:摘要提视频流,引言用码率自适应解释偏差,第 2 节单开一节用真实数据演示现有模拟器错在哪,模型节一直拿它当例子,评测最后用它改进一个算法并部署。
- Dirigent:第一页实测问题,引言追到根因,一张两列表"现状里造成问题的特征 | 对应的设计原则",设计节小节标题就是这些原则,评测复现图 1 的实验。
- HyperTurtle:一个通用机制配三个子系统,分析、设计、评测三节都按这三项排,分析节每项末尾用一句 Takeaway 收口。

给观察或缺陷起名字(GPU-1、NPU-1),后文直接引名字。

## 二、图 1:只讲问题

图 1 多是单栏小图,只说明"问题是什么",不画完整系统。放首页时在右栏顶,高约页面五分之一到三分之一。

实测数据(Dirigent、FastCommit):堆叠柱,横轴是压力大小,要解决的那一段越长越高;或上下两条时间序列,旧系统在上、我们在下,用双头箭头直接标"低多少、快多少"。

改前改后(HyperTurtle、CausalSim),单栏两联,布局完全相同,只改一处:

```
+---------------------------+
| (a) today                 |   event -> kernel -> exit -> hypervisor
| (b) ours                  |   event -> [new hook] -> done
+---------------------------+
```

方案并排打勾打叉(PIT):三格是现有做法 A、现有做法 B、本文,每格同样的小示意图,下面 2 到 3 个短语,好的打绿勾,差的打红叉。

## 三、设计总览图

放设计节开头,通栏或单栏,多在第 4 到 8 页。

分层三块(Honeycomb):

```
+------------------+------------------+------------------+
|  system layers   |  code snippet    |  memory layout   |
+------------------+------------------+------------------+
     same data = same colour, lines cross the panels
```

在线和离线(SuperBench):左右两大模块,上下分在线和离线,黑圈编号 1 到 7 标流程,正文按号逐条讲,框里填一个小例子(8 个节点进,2 个坏节点出)。

颜色有固定含义,在图注或图例里写明:绿框是可信部分,实线在线、虚线离线,红色是和旧做法不同的地方。

```
Figure 4: The overall architecture of X. Left: ... Middle: ... Right: ... Green boxes are [trusted components].
```

## 四、性能图

- 分组柱状图为主,一页排几张,图例放上方多张共用,用斜线和横线填充,黑白打印也能分清。
- 其次是 CDF、带"更好"箭头的权衡散点、吞吐对时延曲线、箱线图。
- 图里画参照线(线速上限、SLA、对角线)。

图注三种写法:

```
Figure 7: **[Short title].** [System] [finding]. Despite [unfavourable condition], [system] still [result] (§x.y).
Figure 8: [Metric] under [scenario]. [System] is limited by [external bound] while [baseline] is bottlenecked by [..]. The dashed line marks [bound].
Figure 9: End-to-end latency and memory of [model] on [hardware].
```

## 五、表格

多是朴素的单栏小表,只有顶线、表头线、底线,字号比正文小一号,大多不加粗不上色。表注在表下。

通栏大表只在两种情况用:和已有系统做功能对比(打勾矩阵),或汇总多配置结果。写改进倍数时放括号里,表下说明相对哪个基线。
