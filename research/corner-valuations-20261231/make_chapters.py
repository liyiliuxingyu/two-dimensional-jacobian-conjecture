"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["corner93","wedge93","symplectic93","twoweights93","rotated93","costfunction93","slope93","nearroot93","lastkey93","tracezero93","prefixbasis93","symgap93","cornerbasis93","graded93","gapratio93","brackets93","cornerexample93","layerbase93","layerpolar93","allconjugates93","reducedtree93","recoverdown93","allloss93","once93","ellipticstart93","derivative93","smallremainder93","fifthorder93","thirdcase93","nexttwo93","threecoeffs93","separatec93","fifthmodel93","fivegraphs93","fivenodes93","twosheets93","tangentmove93","realorder93","foursets93","nonrealnode93","firstdisjoint93","leftlevel93","levelsides93","secondnode93","acrosssecond93","rightturn93","noright93","threeinstead93","thirdcontacts93","changes93","movingunion93","outside93","applylayers93","normalclosure93","recheckpole93","recheckweight93","tailcompare93","oneextra93","rationalize93","binomial93","positiveproof93","lastwindow93","quarticparam93","quarticresult93","matrixbase93","finalcut93","activelevels93","nodeblocks93","averages93","diagonal93","collapse93","sumbound93","outerbound93","minimalsheets93","doubleedge93","residualpair93","vertexproof93","saturatedcost93","cubictail93","twosigns93"]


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
