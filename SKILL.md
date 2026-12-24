---
name: conference-paper
description: "会议和期刊论文写作指南。起草、修改、检查论文的任何部分时使用:故事主线和场景、标题、摘要、引言、相关工作、方法、实验、公式和数字、页面安排、主图设计、图注、表格、附录、投稿前自查。按赛道给写法(ACL/NLP、ML、语音、视觉、系统、HCI、IJCAI/AAAI、ACM MM、ICME、数据集与基准、期刊、立场论文)。Use when writing, revising or checking a conference or journal paper, or designing its figures and tables."
---

# Conference paper

- 总指南: [references/guide.md](references/guide.md)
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

## 怎么读

1. guide.md 一到五节全读:总原则、像论文不像技术报告、通用写法、公式和数字、图表和版面。
2. guide.md 第六节读目标赛道那一小节,用 `grep -n "^##" references/guide.md` 找行号。
3. 读对应的 tracks 文件。
4. 写完过一遍第七节的自查清单。

第一节的总原则是硬要求,照做。其余部分是各赛道的常见写法。

## 动笔顺序

先定结构和图,再写正文。

1. 定一根贯穿的线:场景、研究问题、编号缺陷、一组数字,选一到两样。
2. 按 tracks 文件里的版式画首页图和通栏图的草图,图里的区域名就是方法的小节名。
3. 列出表格的行和列,写好表注。
4. 写引言,沿着图走读。
5. 写方法、实验、相关工作、摘要、结论。

## 和实际论文对不上时

以目标会议最近发表的同类论文为准。发现指南和它们不一样,把每一处差别列给作者,由作者决定改不改。
