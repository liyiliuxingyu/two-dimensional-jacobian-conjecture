"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["etaleaudit101","affineaudit101","baseaudit101","bracketorder101","centertrace101","tracesymmetric101","residuetrace101","horizontallines101","chartchoice101","quadratictrace101","pairsplit101","principalparts101","oddparts101","onlypoles101","singlepole101","oddmixed101","twopoles101","nomixed101","localformal101","exactpairs101","oddprimitive101","oddnormal101","oddopen101","fixedvertex101","forcedpole101","fixedtower101","freerotation101","dvariables101","manycentral101","excludedtwo101","gapthree101","oddcover101","rootinfinity101","oddinertia101","oddcharts101","oddrectangle101","realizedtwo101","nosymmetry101","quadraticformal101","oddfinite101","generalvertex101","characterone101","cyclicpoles101","cyclicinterpolation101","cyclicremainder101","nomixinghigher101","uniquehigher101","normalprincipal101","normalregular101","regularzero101","fixedhigher101","cyclicstep101","onecritical101","directpair101","directsmall101","coefficientroute101","powerleading101","integralshortcut101","formalvertex101","generaltest101","highodd101","manydegrees101","twoextensions101","criticalcircles101","criticalgroup101","rootbase101","productdisc101","sumzero101","sumquotient101","monodromyformula101","movingblocks101","fixedramification101","fixedgroup101","fixedblocks101","automorphisms101","noddeck101","sumformal101","grouptest101","scopeaudit101","nextcritical101"]


def inline(s):
    s = re.sub(r"\*\*([^*]*\$[^*]*)\*\*", r"\1", s)
    def plain(t):
        t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
        for a in "_&#%":
            t = t.replace(a, "\\"+a)
        t = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", t)
        return t
    return "".join(v if v.startswith("$") else
                   r"\texttt{"+plain(v[1:-1])+"}" if v.startswith("`") else plain(v)
                   for v in re.split(r"(\$[^$]*\$|`[^`]*`)", s))


def render(name):
    display = table = False
    source = (HERE / (name + ".md")).read_text(encoding="utf8")
    source = re.sub(r"(\\tag\{[^}]*\})(\s*\\end\{(?:aligned|gathered)\})",
                    r"\2 \1", source)
    for s in source.splitlines()+[""]:
        if table and not s.startswith("|"):
            yield r"\bottomrule\end{tabular}\end{center}"
            table = False
        if s == "$$":
            yield r"\]" if display else r"\["
            display = not display
        elif display:
            if s.strip():
                yield s.rstrip()
        elif s.startswith("|"):
            fields = [v.strip() for v in s[1:-1].split("|")]
            if not table:
                yield r"\begin{center}\small\begin{tabular}{"+"l"*len(fields)+r"}\toprule"
                table = True
            if fields[0].startswith("-"):
                yield r"\midrule"
            else:
                yield " & ".join(map(inline, fields)) + r"\\"
        elif s.startswith("# "):
            title = s[2:]
            title_tex = inline(title)
            if "$" in title:
                title_tex = r"\texorpdfstring{"+title_tex+"}{"+inline(title.replace("$",""))+"}"
            yield r"\chapter{"+title_tex+"}"
        elif s.startswith("## "):
            title=s[3:]
            tex=inline(title)
            if "$" in title:
                tex=r"\texorpdfstring{"+tex+"}{"+inline(title.replace("$",""))+"}"
            yield r"\section{"+tex+"}"
        else:
            if s.startswith("- "):
                s = "* " + s[2:]
            if s.startswith("* ") or re.match(r"^\d+\. ", s):
                yield r"\par\noindent " + inline(s.replace("* ", "· ", 1) if s.startswith("* ") else s)
            else:
                if ".lean" in s or ".py" in s:
                    yield r"{\raggedright "+inline(s)+r"\par}"
                else:
                    yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
