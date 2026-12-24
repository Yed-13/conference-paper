# 视觉会议(CVPR、ICCV、ECCV):主线、主图、图注、表格

依据 6 篇 oral 的前 8 页(看过页面,为 arXiv 版)。样本小,当作常见样子,不当比例。

## 一、主线

第 1 页就要让人看见结果。主线常是一个能力范围或一个问题设置:"参考图 1 张到 100 张都行"从摘要写起,图 1 按行展示,定性图按 1/10/100 张分行,主表按同样三组分栏(CAP4D)。

## 二、主图

首页图有四种常见内容:输入到输出的效果、问题设置加对比、动机照片、效果对速度的散点。通栏和单栏各占约一半。通栏图可以放在摘要之上。

三列场景(Continuous 3D Perception Model),通栏,摘要上方:

```
      input case A           input case B           input case C
  [ frames strip    ]    [ frames strip    ]    [ frames strip    ]
  [ reconstruction  ]    [ reconstruction  ]    [ reconstruction  ]
     **Name A**             **Name B**             **Name C**
```

问题场景加 2×2 消融式对比(Eclipse):

```
+---------------------+---------------+---------------+
| cartoon of the      | no factoring  | no occlusion  |
| problem setup       +---------------+---------------+
|                     |     ours      | ground truth  |
+---------------------+---------------+---------------+
```

做不到的输出直接画 X。

另外多数还有一张通栏方法总图。大的定性对比图放后面:行是样例,列是方法,本文放最右或紧挨真值。

## 三、图注和表注

图注比语音长,常写读图顺序和结论,开头多有加粗小标题。表注多在表下方。

```
Figure 1: **[Method] [what it can do].** Top: [input]. Bottom: [output].
Figure 6: **[Short title].** [What ours does better]. [What each row is]. [One trade-off]. Look at [row, detail].
```

## 四、表格

通栏放页顶,多在第 6、7 页:

```
                         Dataset 1                Dataset 2
Method             PSNR (up)  LPIPS (down)   PSNR (up)  LPIPS (down)
-------------------------------------------------------------------
Offline methods (group row)
...
Online methods (group row)
...
Ours                 **..**      **..**        **..**      **..**
```

数据集做一级表头,行按方法类别分组,指标名带箭头,最优加粗、次优下划线,字号比正文小一号以上。
