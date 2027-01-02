"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["fullchoice87","lowtrace87","firstnoise87","laterows87","pairedroot87","fifthlocal87","fifthsplit87","wildlabel87","averaging87","circulant87","thirds87","latesummary87","recheckdistances87","thirdcheck87","fifthresponse87","maxshift87","etaodd87","rows87","characters87","modtwentyfive87","smallorders87","thirdorder87","allexact87","numerics87","nextboundary87","allwide87","allcount87","longshort87","neqdegrees87","lastcell87","everyouter87","outsideproblem87","largestsupport87","outerexponents87","parity87","largestbound87","sixonly87","oddeven87","keepthird87","noalternating87","testpoly87","lowersupport87","integerrow87","secondblock87","fewrows87","lateeven87","necessarylate87","orderthree87","orderfour87","ordersix87","edgeverify87","upperthree87","shiftthree87","largethree87","oddfour87","halfbelow87","halftail87","twoerrors87","invariant87","quartergrid87","quarterindex87","quartererrors87","quarternooverlap87","quarterpair87","quarterhalf87","quarterwindow87","quartertest87","lastdrop87","finaldivisor87","rotinterpolation87","orderdigits87","smallall87","ordercheck87","symmetricbase87","invertgrid87","firstchange87","determinant87","positivemirror87","paramgrid87","endquarter87"]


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
