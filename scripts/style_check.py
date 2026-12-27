#!/usr/bin/env python3
"""检查论文的分号、冒号、破折号、口语词和模型常用词,对照同赛道已发表论文。

用法: python3 style_check.py 论文.pdf [赛道]
      python3 style_check.py main.tex sec/*.tex [赛道]
PDF 需要 pdftotext (poppler)。赛道: benchmarks hci icme ijcai-aaai journal ml mm nlp position speech systems vision
基线: 2024 到 2026 年发表的论文,数值是每千词的中位数、75 分位、90 分位。
连接词密度的参照来自 2019 到 2021 年的论文。抽取有噪声,逐句看过再改。
"""
import sys,re,os,html,subprocess,tempfile,statistics,collections
BASE={"benchmarks": {"n": 125, "cap": 5, "semi": [0.47, 1.2, 2.21], "colon": [2.89, 4.15, 6.07], "emdash": [0.0, 0.69, 1.47]}, "hci": {"n": 32, "cap": 15, "semi": [0.83, 1.69, 2.86], "colon": [2.86, 3.52, 3.96], "emdash": [1.05, 2.01, 2.36]}, "icme": {"n": 43, "cap": 2, "semi": [0.34, 1.02, 1.76], "colon": [4.72, 7.12, 10.8], "emdash": [0.0, 0.3, 0.7]}, "ijcai-aaai": {"n": 138, "cap": 4, "semi": [0.45, 1.05, 2.1], "colon": [3.88, 5.48, 7.16], "emdash": [0.0, 0.23, 0.92]}, "journal": {"n": 132, "cap": 14, "semi": [0.94, 2.21, 3.02], "colon": [3.5, 4.68, 5.72], "emdash": [0.16, 0.65, 1.85]}, "ml": {"n": 123, "cap": 6, "semi": [0.65, 1.31, 2.22], "colon": [3.85, 5.4, 7.1], "emdash": [0.0, 0.53, 1.18]}, "mm": {"n": 35, "cap": 2, "semi": [0.22, 0.45, 0.96], "colon": [4.25, 5.28, 6.98], "emdash": [0.0, 0.29, 0.8]}, "nlp": {"n": 121, "cap": 7, "semi": [0.89, 1.72, 2.58], "colon": [3.72, 5.28, 7.62], "emdash": [0.26, 0.93, 2.1]}, "position": {"n": 123, "cap": 11, "semi": [1.02, 1.82, 2.92], "colon": [2.89, 4.13, 5.87], "emdash": [0.88, 2.64, 4.88]}, "speech": {"n": 148, "cap": 2, "semi": [0.35, 0.93, 1.91], "colon": [2.73, 4.69, 6.97], "emdash": [0.0, 0.45, 1.74]}, "systems": {"n": 123, "cap": 13, "semi": [0.75, 1.48, 2.72], "colon": [2.29, 3.24, 4.09], "emdash": [0.25, 0.88, 1.52]}, "vision": {"n": 72, "cap": 4, "semi": [0.44, 0.98, 1.64], "colon": [3.44, 4.92, 6.52], "emdash": [0.29, 0.87, 1.46]}}
ABBR=r"(e\.g|i\.e|et al|Fig|Figs|Eq|Eqs|Sec|vs|cf|resp|approx|Tab|Ref|No|w\.r\.t|etc|Dr|St|Alg|App|Def|Thm)\."
COLLOQ={k:re.compile(r"(?<![\w-])(%s)(?![\w-])"%v,re.I) for k,v in {
 "a lot of / lots of":"a lot of|lots of","a bit":"a bit","kind of / sort of":"(?<!a )(?<!this )(?<!any )(?<!what )(?<!each )(?<!the )(?:kind of|sort of)","pretty (adv)":"pretty (?!print)","really":"really","basically":"basically","actually":"actually","just":"just","super":"super(?= \\w)","huge":"huge","big":"big(?! data)","get/gets/got":"get|gets|got|getting","thing(s)":"things?","stuff":"stuff","figure out":"figur(?:e|es|ed|ing) out","come up with":"com(?:e|es|ing) up with|came up with","look at":"look(?:s|ed|ing)? at","turn out":"turn(?:s|ed)? out","deal with":"deal(?:s|ing)? with|dealt with","find out":"find(?:s|ing)? out|found out","a bunch / tons":"a bunch of|tons of","way more/less":"way (?:more|less|better|worse)","boil down":"boil(?:s|ed)? down","in a nutshell":"in a nutshell","shine / struggle":"shines?|struggl(?:e|es|ed|ing)","the catch / upshot / twist":"the (?:catch|upshot|twist|kicker)","here's / let's":"here's|let's","enough is enough":"good enough","no longer / anymore":"anymore"}.items()}
LLMW={w:re.compile(r"\b(%s)\b"%p,re.I) for w,p in {"delve":"delv\\w+","crucial":"crucial(?:ly)?","pivotal":"pivotal","underscore":"underscor(?:es?|ed|ing)","showcase":"showcas\\w+","leverage":"leverag\\w+","intricate":"intrica\\w+","seamless":"seamless(?:ly)?","comprehensive":"comprehensive(?:ly)?","notably":"notably","additionally":"additionally","moreover":"moreover","furthermore":"furthermore"}.items()}
OPEN=["But","And","So","Yet","Also","However","Moreover","Furthermore","Additionally","Thus","Therefore","Hence","Consequently","Notably","Specifically","In particular","In contrast","For example","For instance","Finally","First","Instead","Here","Overall","Indeed","Meanwhile","Nevertheless","To this end","In this paper","We"]
CAP=re.compile(r"^(Figure|Fig\.|FIGURE|FIG\.|Table|TABLE)\s*([\dIVXL]+)\s*([:.|]|$)")
HEAD=re.compile(r"^((\d{1,2}(\.\d{1,2})*\.?)|([IVX]{1,5}\.)|([A-K]\.))\s*[A-Z]")
def join(lines):
    s=""
    for t in lines:
        if s.endswith("-") and t[:1].islower(): s=s[:-1]+t
        else: s=(s+" "+t).strip()
    return s
def sents(p):
    p=re.sub(ABBR,lambda m:m.group(0).replace(".","∯"),p)
    return [x.replace("∯",".").strip() for x in re.split(r"(?<=[.?!])\s+(?=[\"“(]?[A-Z])",p) if len(x.split())>=3]
CONN=re.compile(r"(?:^|[.?!]\s+)(However|Therefore|Thus|Moreover|Furthermore|Specifically|For example|For instance|In addition|Additionally|Although|While|Here|Consequently|Hence|Nevertheless|In contrast|Meanwhile)\b")
PERSON={k:re.compile(v,re.I) for k,v in {
 "拟人 (knows/asks/says/hears...)":r"\b(model|system|method|network|agent|loss|test|classifier|detector)s? (knows?|asks?|says?|tells?|hears?|waits?|listens?|sees?|decides?)\b",
 "胜负词 (beats/wins)":r"\b(beats?|wins?|winner)\b",
 "数字对数字的 against":r"\d[\d.]*\s*%?\s+against\s+[\d.]*\d",
 "句中 , so":r", so (?!that\b|far\b)"}.items()}
KNOWN=r"(abstract|introduction|relatedwork|conclusions?|acknowledge?ments?|references|bibliography|method(s|ology)?|experiments?|discussion|limitations?|background|evaluation|results)"
def ishl(t):
    f=re.sub(r"\s","",t).lower()
    if re.fullmatch(r"(\d{1,2}\.?|[ivx]+\.)?"+KNOWN,f): return True
    return bool(re.fullmatch(r"(\d{1,2}(\.\d{1,2})?\.?|[IVX]{1,5}\.)\s+[A-Z][A-Za-z][A-Za-z ,:&\-]{1,55}",t)) and len(t.split())<=8
def split_block(b):
    x0,y0,x1,y1,h,lines=b; out=[];cur=[]
    for l in lines:
        if ishl(l[0]):
            if cur: out.append(cur)
            out.append([l]); cur=[]
        else: cur.append(l)
    if cur: out.append(cur)
    if len(out)<2: return [b]
    step=(y1-y0)/max(1,len(lines)); res=[];k=0
    for seg in out:
        res.append([x0,y0+k*step,x1,y0+(k+len(seg))*step,h,seg]); k+=len(seg)
    return res
def order(p):
    W=p["W"]; bs=p["b"]
    nw=lambda b:sum(len(l[0].split()) for l in b[5])
    tot=sum(map(nw,bs)) or 1
    if sum(nw(b) for b in bs if b[0]>0.48*W and b[2]-b[0]<0.55*W)/tot<0.2: res=bs
    else:
        res=[];L=[];R=[]
        for b in sorted(bs,key=lambda b:b[1]):
            if b[2]-b[0]>0.6*W: res+=L+R+[b]; L=[];R=[]
            elif (b[0]+b[2])/2<W/2: L.append(b)
            else: R.append(b)
        res+=L+R
    return [c for b in res for c in split_block(b)]

def parse(x):
    pages=[]
    for m in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>',x,re.S):
        blocks=[]
        for b in re.finditer(r'<block xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</block>',m.group(3),re.S):
            lines=[];hs=[]
            for l in re.finditer(r'<line xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</line>',b.group(5),re.S):
                ws=[html.unescape(w) for w in re.findall(r'<word [^>]*>(.*?)</word>',l.group(5))]
                if ws: lines.append([" ".join(ws),float(l.group(1)),float(l.group(3))]); hs.append(float(l.group(4))-float(l.group(2)))
            if lines: blocks.append([float(b.group(i)) for i in range(1,5)]+[statistics.median(hs),lines])
        pages.append(dict(W=float(m.group(1)),H=float(m.group(2)),b=blocks))
    return pages
def from_pdf(f):
    with tempfile.TemporaryDirectory() as d:
        x=os.path.join(d,"x.html"); subprocess.run(["pdftotext","-bbox-layout",f,x],check=True,capture_output=True)
        pages=[dict(p,b=order(p)) for p in parse(open(x,encoding="utf8",errors="replace").read())]
    hs=collections.Counter()
    for p in pages:
        for b in p["b"]: hs[round(b[4]*2)/2]+=sum(len(l[0].split()) for l in b[5])
    body=hs.most_common(1)[0][0]; out=[]
    for i,p in enumerate(pages):
        for b in p["b"]:
            flat=re.sub(r"\s","",b[5][0][0]).lower()
            if i>=2 and re.fullmatch(r"(\d{1,2}\.?|[ivx]+\.)?(references|bibliography)",flat): return out
            text=join([l[0] for l in b[5]]); toks=text.split()
            if CAP.match(b[5][0][0]) or not body*0.88<=b[4]<=body*1.13 or len(toks)<8: continue
            if sum(bool(re.fullmatch(r"""[(\["“]?[A-Za-z][A-Za-z'’\-]*[)\]"”.,;:?!]*""",t)) for t in toks)/len(toks)<0.6: continue
            out.append(text)
    return out
def from_tex(files):
    out=[]
    for f in files:
        s=open(f,encoding="utf8",errors="replace").read()
        s=re.sub(r"(?<!\\)%.*","",s)
        if "\\begin{document}" in s: s=s.split("\\begin{document}",1)[1]
        s=re.sub(r"\\begin\{(equation|align|gather|table|figure|tabular|algorithm|lstlisting|verbatim|thebibliography)(\*?)\}.*?\\end\{\1\2\}"," ",s,flags=re.S)
        s=re.sub(r"\$\$.*?\$\$|\$[^$]*\$|\\\[.*?\\\]"," X ",s,flags=re.S)
        s=re.sub(r"\\(cite\w*|ref|eqref|label|url|includegraphics|input|bibliography\w*)\*?(\[[^\]]*\])*\{[^}]*\}","",s)
        s=s.replace("\\;"," ").replace("---","—")
        s=re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?","",s).replace("{","").replace("}","").replace("~"," ")
        out+=[" ".join(p.split()) for p in re.split(r"\n\s*\n",s) if len(p.split())>=8]
    return out
def main():
    args=sys.argv[1:]
    if not args: sys.exit(__doc__)
    track=args.pop() if args[-1] in BASE else "nlp"
    paras=from_pdf(args[0]) if args[0].lower().endswith(".pdf") else from_tex(args)
    paras=[p.replace("’","'") for p in paras]; text=" ".join(paras); W=len(text.split())
    if not W: sys.exit("没有抽到正文")
    S=[x for p in paras for x in sents(p)]
    semi=[]
    for s in S:
        n=re.sub(r"\([^()]*\)|\[[^\[\]]*\]","",s).count(";")
        semi+=[s]*n
    b=BASE[track]; k=1000/W
    conn=len(CONN.findall(text))*1e4/W
    nums=dict(semi=len(semi)*k,colon=len(re.findall(r"(?<!http)(?<!https)(?<!\d):(?!\d|//)",text))*k,emdash=(text.count("—")+len(re.findall(r"\s–\s",text)))*k)
    print(f"正文 {W} 词, 赛道 {track} (基线 n={b['n']})")
    if W<500: print("  抽到的正文很少,确认传的是全文而不是单张图")
    for key,name in (("semi","分号(括号外)"),("colon","冒号"),("emdash","破折号")):
        v=nums[key]; med,p75,p90=b[key]; flag="超过 90 分位" if v>p90 else "超过 75 分位" if v>p75 else "正常"
        print(f"  {name}: {v:.2f}/千词  基线中位 {med}, P75 {p75}, P90 {p90}  -> {flag}")
    print(f"  整篇分号 {len(semi)} 个, 本赛道参考上限 {b['cap']}" + ("  -> 超了" if len(semi)>b["cap"] else ""))
    print(f"  句首连接词: {conn:.1f}/万词  录用论文中位约 38, 十分之九在 21 以上" + ("  -> 偏少" if conn<21 else ""))
    lens=[len(s.split()) for s in S]
    if lens: print(f"  句长中位 {statistics.median(lens)} 词, 超过 40 词的句子 {sum(l>40 for l in lens)} 个")
    for title,D in (("口语词",COLLOQ),("拟人、胜负词和对照写法",PERSON),("模型常用词",LLMW)):
        hits={n:[s for s in S if r.search(s)] for n,r in D.items()}
        hits={n:v for n,v in hits.items() if v}
        if hits:
            print(f"\n{title}:")
            for n,v in sorted(hits.items(),key=lambda x:-len(x[1])): print(f"  {n}: {len(v)} 句, 例: {v[0][:160]}")
    if semi:
        print("\n带分号的句子:")
        for s in dict.fromkeys(semi): print("  -",s[:240])
if __name__=="__main__": main()
