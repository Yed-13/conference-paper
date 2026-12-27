# 标点和语域

像论文的语言,问题多半不在个别俚语,而在标点、连接词和句子形状。写完一节照这里过一遍,最后跑脚本(文末)。

数据来自 12 个赛道的已发表论文,2019 到 2021 年和 2024 到 2026 年两批共两千多篇,按正则计数,有噪声,看数量级。下文"基准"指这些论文。

按问题大小排:

1. 句子之间缺逻辑连接词
2. 分号、冒号用得太密
3. 拟人、比喻、胜负词和日常动词
4. 短句、格言和口号式标题
5. 堆模型偏爱的词

## 一、连接词

已发表论文里,句首的连接词和让步从句开头(下表这类)中位每万词约 38 个,十分之九的论文在 21 个以上。一篇稿子几乎找不到 However、Therefore,读起来就像解说词,靠冒号、", so" 和短句硬接。这是改稿时最容易漏掉的一项。

| 句首 | 每万词 | 用过的论文 |
|---|---|---|
| However | 9.3 | 92% |
| For example | 4.0 | 65% |
| Thus | 3.1 | 55% |
| While | 3.1 | 56% |
| Therefore | 2.9 | 58% |
| Specifically | 2.4 | 47% |
| Moreover | 2.3 | 50% |
| In addition | 2.1 | 52% |
| Here | 2.0 | 46% |
| Although | 1.6 | 47% |

- 只在确实有转折、因果、举例关系的地方加,不为凑数机械插入。
- 句中的 ", so ..." 在正式论文里很少。改成 Therefore、Consequently、and therefore,或把原因提前: Since ...、owing to、due to。
- "冒号加一整句解释" 偶尔用可以,连着用像讲稿。改成 because、in that,或另起一句。
- 对已有工作转折: However、Despite ..., ...。两个对象对比: In contrast、..., whereas ...。让步: Although ..., ...。反预期: Nevertheless、Surprisingly,一篇一处。
- ; however, 和 ; therefore, 改成句号开头。

## 二、分号

只数括号外的分号。括号里分隔引用的那种不算。

| 赛道 | 中位(每千词) | 75 分位 | 整篇没有分号的论文 | 按 75 分位折算的整篇个数 |
|---|---|---|---|---|
| 期刊 | 0.94 | 2.21 | 8% | 14 |
| 立场 | 1.02 | 1.82 | 15% | 11 |
| NLP | 0.89 | 1.72 | 17% | 7 |
| HCI | 0.83 | 1.69 | 6% | 15 |
| 系统 | 0.75 | 1.48 | 9% | 13 |
| ML | 0.65 | 1.31 | 16% | 6 |
| 数据集与基准 | 0.47 | 1.20 | 24% | 5 |
| IJCAI、AAAI | 0.45 | 1.05 | 32% | 4 |
| ICME | 0.34 | 1.02 | 47% | 2 |
| 视觉 | 0.44 | 0.98 | 26% | 4 |
| 语音 | 0.35 | 0.93 | 45% | 2 |
| ACM MM | 0.22 | 0.45 | 40% | 2 |

数是 2024 到 2026 年的论文。抽取里混进了一些公式记号和引用串,真实的数还要低一些。

规则:

- 默认用句号。
- 整篇个数不超过上表最后一列,密度最好在每千词 0.7 以下。
- 连接两个完整句子的分号另算: 8 页稿全文两三处,4 页稿最多一处。
- 摘要不用分号。录用论文摘要里带分号的只有 3% 到 15%。
- 同一段不连续两句用分号。
- 压分号时不改用破折号。

分号在已发表论文里主要干什么(抽样估计):

| 场景 | 约占 | 留不留 |
|---|---|---|
| 列举,各项内部已经有逗号,常配冒号引出和 (1)(2)(3) | 六成弱 | 留。项内没有逗号就用逗号 |
| 后句解释前句 | 一成 | 改句号、冒号或 because |
| 补充事实、指路 | 一成弱 | 改句号或括号: (see Appendix B) |
| 两个结构对称的分句作对照 | 不到一成 | 可以留,也可用 whereas |
| ; however, / therefore, | 不到一成 | 改句号开头 |
| 过渡短语、结果承接 | 很少 | 改 For example,、, which、This ... |

分情况定义(if ...; otherwise ...)是固定写法,保留。

两种误用不要出现。一是分号后面不是完整句子,例如接分词短语或 which、because、except 引导的从句,这里用逗号。二是引出清单时用了分号,这里用冒号: three settings: clean, noisy and reverberant。

改法示例:

| 原句 | 改成 |
|---|---|
| The probe is cheap; however, it misses rare errors. | The probe is cheap. However, it misses rare errors. |
| We test five encoders; Appendix B lists their settings. | We test five encoders (settings in Appendix B). |
| The split is speaker-disjoint; no voice appears on both sides. | The split is speaker-disjoint, so that no voice appears on both sides. |
| The cache is shared; this removes the second pass. | Because the cache is shared, the second pass is unnecessary. |

## 三、冒号、破折号、缩写

- 冒号几乎每篇都有,中位每千词 2.3 到 4.7,看赛道(脚本把标签式冒号也算了,偏高)。用来引出清单或具体内容,别当通用连接词。
- 破折号: 多数赛道有四成以上的论文一个也没有。不用。
- 缩写 don't、it's 不用。论文里见到的缩写多来自引文和数据样例。HCI 的受访者引语除外。

## 四、口语和拟人

### 拟人

基准里 model、system、test 后面接这些动词极少见(每万词 0.02 以下)。model learns、captures、predicts 是领域惯用语,可以用。

| 不要 | 改成 |
|---|---|
| the model knows | has access to、encodes |
| asks | queries、requires、requests |
| says、tells | indicates、reports、outputs |
| hears | receives、takes as input |
| waits、listens | delays its output until、conditions on |
| sees | is given、is trained on、is exposed to |
| decides | selects、determines |

### 胜负词和比喻

| 不要 | 改成 |
|---|---|
| A beats B | A outperforms B |
| there is no clear winner | no method performs best in all settings |
| this does the heavy lifting | most of the improvement is attributable to this component |
| averaging hides / buries the problem | the aggregate metric does not reveal this degradation |
| knob、dial | parameter that controls |
| blind to | insensitive to |
| the gap blows up | the gap increases sharply |

### 动词短语和日常词

| 不要 | 改成 |
|---|---|
| figure out、find out | determine、find that |
| come up with | devise、propose |
| end up、turn out | finally、we find that |
| carry over | transfer、generalize to |
| give up | sacrifice、forgo |
| show up | appear、occur |
| settle on | select、converge to |
| get X wrong | misclassify、fail on |
| look at | examine、analyze |
| deal with | handle、address |
| a lot of work | has been studied extensively |
| big | large、substantial |
| just、really、actually | 多数直接删 |

carry out、point out、rule out 是正常书面语,不用改。

### 数字对比

基准里写 compared with 和 respectively 的论文各约八成,写 "X% against Y%" 的几乎没有。

- A gets 80% against 60% for B → A achieves 80% accuracy, compared with 60% for B.
- Error is 3 on one set, 5 on the other → The errors on the two sets are 3 and 5, respectively.

### 聊天和讲故事

- 第二人称、let's、Imagine you ...、祈使句叙事都不用。建议写成 We recommend that ...。
- somebody、nobody、everyone 改成 few studies、no existing method、users。
- "Consider a ..." 开头形式化一个问题是正常写法。

## 五、短句、格言和标题

- 带动词且不超过 6 个词的句子,基准里每千句约 6 个。一页出现两三个"结论式短句"就很扎眼。并进前一句,补上条件和依据。
- 段末不放单独点题的短句。
- 对仗和格言不用: Fast is easy. Accurate is hard. → Although low latency is readily achieved, maintaining accuracy remains challenging.
- 不预告句数: Two facts follow. → These results have two implications.
- 论文题目带限定动词的约 3%,问句约 1%。冒号很常见。
- 小节标题用名词或动名词短语,结论写进该节首句。问句小节在 NLP、HCI、系统里有,全文一两处,且要是真的研究问题。分析类和部分获奖论文的结论式标题见 guide.md 3.2。

## 六、模型偏爱的词

这些词 2019 到 2021 年还很少,最近两年涨了几倍,审稿人对它们敏感。

| 词(每万词) | 2019-2021 | 2024-2026 |
|---|---|---|
| crucial | 0.8 | 2.3 |
| additionally | 1.4 | 3.7 |
| leverage | 2.2 | 4.9 |
| comprehensive | 0.7 | 2.9 |
| notably | 0.4 | 1.7 |
| underscore | 0.03 | 0.9 |
| delve | 0.04 | 0.3 |

句首的 Additionally 从每千句 2 个涨到 8 个。delve、underscore、pivotal、showcase、intricate、seamless 直接换掉,其余一段最多一个。反过来也不要靠堆这些词让稿子"显得正式"。

## 七、结果怎么陈述

1. 指表: Table N reports ...,或句尾 (Table N),不要每句都挂。
2. 主结论: Our method achieves / obtains / outperforms ... compared with ...
3. 解释: This suggests that ...、..., indicating that ...、This can be attributed to ...
4. 例外: However, ... except on ...

- 测量结果用肯定语气。对原因的推测用 may 或 likely,一句一个,不层层加限定。
- 常用动词按频率: achieve、show、obtain、lead to、demonstrate、result in、indicate、outperform、suggest、we find、we observe、yield。轮换着用。
- 强调靠位置和数值: 结论放段首,给差值和区间。significantly 只在做过检验时用统计含义。
- Note that 是正常写法,基准里三分之二的论文用过。

## 八、句长、人称和问句

- 句长中位 19 到 22 词。超过 40 词的句子占 4% 到 9%,不超过 10 词的占 10% 到 14%。长短交替,但不靠连串短句做节奏。
- we 是正常写法,每千词 8 到 15 个。说自己做了什么用主动句: We train ...,不绕成被动。
- 问句不忌讳: 立场、HCI 和系统论文一半以上至少有一个(多是研究问题),视觉、语音、ICME 少见。
- 感叹号不用。

## 九、不必改

the key idea、bottleneck、collapse(术语)、even、exactly、in particular、let the model do、by itself、N times larger、far more、偶尔一个设问。

## 十、首句

引言第一句按 2024 到 2026 年的 1,100 篇逐条归类(单人判读,个位数的差别不要当真):

| 开头 | 约占 |
|---|---|
| 趋势或进展 | 41% |
| 重要性或应用事实 | 26% |
| 任务或对象的定义 | 17% |
| 直接给缺口或困难 | 12% |
| 场景、引语、问句 | 3%(立场论文约 10%,其余赛道多为 0 到 1%) |

趋势类开头比 2019 到 2021 年多了,ML 和 NLP 近一半。首句里 crucial、fundamental 一类拔高词的比例也接近翻倍,少用。

可用句式:

- [TASK] is the problem of [VERB-ing] [OUTPUT] from [INPUT].
- [METHODS] have made rapid progress on [TASKS], which [CONSEQUENCE].
- Many [APPLICATIONS] rely on [CAPABILITY] to [GOAL].
- Although [METHODS] work well in [SETTING A], they fail to [REQUIREMENT] in [SETTING B].

## 自查脚本

```bash
python3 scripts/style_check.py paper.pdf nlp
```

路径相对本 skill 目录。也可以传 `.tex` 文件。第二个参数是赛道: benchmarks hci icme ijcai-aaai journal ml mm nlp position speech systems vision。

它报: 分号、冒号、破折号对照赛道基线,句首连接词密度,句长,口语和拟人词命中的句子,模型偏爱词命中的句子,以及全部带分号的句子。PDF 需要 poppler 的 pdftotext。抽取有噪声,逐句看过再改。
