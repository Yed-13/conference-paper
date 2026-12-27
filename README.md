# conference-paper

会议和期刊论文写作指南,做成了 Claude Code 的 skill。

安装:

```bash
git clone https://github.com/Yed-13/conference-paper.git ~/.claude/skills/conference-paper
```

指南在 `references/guide.md`,人也可以直接读。标点和语域在 `references/style.md`,图表在 `references/figures.md`。

检查一篇稿子的分号、冒号、破折号、连接词和口语写法(PDF 需要 poppler):

```bash
python3 scripts/style_check.py paper.pdf nlp
```
