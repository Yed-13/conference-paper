---
name: conference-paper
description: "会议和期刊论文写作指南。起草、修改、检查论文的任何部分时使用:故事主线和场景、标题、摘要、引言、相关工作、方法、实验、公式和数字、页面安排、主图设计、图注、表格、附录、版面整洁、标点和语域(分号、连接词、口语化和拟人)、图表选型和美观、完成前清单(主图、图注、补充材料包)。按赛道给写法(ACL/NLP、ML、语音、视觉、系统、HCI、IJCAI/AAAI、ACM MM、ICME、数据集与基准、期刊、立场论文)。Use when writing, revising or checking a conference or journal paper, or designing its figures and tables."
---

# Conference paper

- 总指南: [references/guide.md](references/guide.md)
- 标点和语域(分号、冒号、连接词、口语和拟人、模型偏爱词、首句): [references/style.md](references/style.md)
- 图表(画图还是用表、各赛道图种、图 1、配色字体、表格、版式): [references/figures.md](references/figures.md)
- 检查脚本: `scripts/style_check.py`
- 各赛道细节(主线、页面安排、主图版式、图注句式、表格、各节写法、附录、自查): `references/tracks/`

| 投稿方向 | 文件 |
|---|---|
| ACL、EMNLP、NAACL | [tracks/acl.md](references/tracks/acl.md) |
| NeurIPS、ICML、ICLR(含语言模型论文) | [tracks/ml.md](references/tracks/ml.md) |
| Interspeech、ICASSP | [tracks/speech.md](references/tracks/speech.md) |
| CVPR、ICCV、ECCV | [tracks/vision.md](references/tracks/vision.md) |
| 数据集与基准 | [tracks/benchmarks.md](references/tracks/benchmarks.md) |
| IJCAI、AAAI | [tracks/ijcai-aaai.md](references/tracks/ijcai-aaai.md) |
| ACM MM | [tracks/multimedia.md](references/tracks/multimedia.md) |
| ICME | [tracks/icme.md](references/tracks/icme.md) |
| OSDI、SOSP、NSDI、ATC | [tracks/systems.md](references/tracks/systems.md) |
| CHI、CSCW、UIST | [tracks/hci.md](references/tracks/hci.md) |
| 期刊长文 | [tracks/journal.md](references/tracks/journal.md) |
| 立场论文 | [tracks/position.md](references/tracks/position.md) |

## 动笔前

- 确认投哪个会议或期刊、哪个赛道。不知道就问。
- 每次都先对比 5 到 10 篇同类论文,做法见 guide.md 第一节开头。

## 文法硬规则

起草每一句时就照做,细节、例外和替换表见 [references/style.md](references/style.md)。

- 默认用句号。分号只用于各项内部有逗号的列举和结构对称的对照。
- 整篇分号上限(个): 语音、ICME、ACM MM 2,IJCAI、AAAI、视觉 4,数据集 5,ML 6,NLP 7,立场 11,系统 13,期刊 14,HCI 15。摘要不用。
- 句子之间用 However、Therefore、For example 这类词接上。不靠冒号、", so" 和短句硬接。
- 冒号只引出清单或具体内容。不用破折号和缩写。
- 模型和系统不写成人(knows、asks、hears),比较不写成输赢(beats、wins),数字对比写 compared with、respectively。
- 不用格言式短句和口号标题。不用 delve、underscore、pivotal、showcase。
- 写完跑 `python3 scripts/style_check.py 论文.pdf 赛道`。

## 怎么读

1. guide.md 一到五节全读:总原则、像论文不像技术报告、通用写法、公式和数字、图表和版面。
2. guide.md 第六节读目标赛道那一小节,用 `grep -n "^##" references/guide.md` 找行号。
3. 读对应的 tracks 文件。
4. 动笔写正文或改语言前读 style.md,画图做表前读 figures.md。起草时就按它写,不留到最后返工。
5. 完成前过第七节的清单,见下。

第一节的总原则照做;其中讲写法的条目和对比结果冲突时,按对比结果。数字属实、引用核实、不放内部和身份信息、会议官方规则,这几条不让步。其余部分是各赛道的常见写法。

## 动笔顺序

先定结构和图,再写正文。

1. 定一根贯穿的线:场景、研究问题、编号缺陷、一组数字,选一到两样。
2. 按 tracks 文件里的版式画首页图和通栏图的草图,图里的区域名就是方法的小节名。
3. 列出表格的行和列,写好表注。
4. 写引言,沿着图走读。
5. 写方法、实验、相关工作、摘要、结论。

## 完成前

说写完、改完或可以投之前,按 guide.md 第七节逐项过:对比往年录用论文、主图、图注、内容、文字、版面、引用、附录和补充材料包、审读和收尾。文字部分先跑 `python3 scripts/style_check.py 论文.pdf 赛道`。每一项写结果和依据。再过一遍目标赛道 tracks 文件末尾的自查。

## 和实际论文对不上时

以对比到的同类论文的实际做法为准,照它们写,并把和指南不一样的地方列给作者。指南文件本身改不改由作者定。
