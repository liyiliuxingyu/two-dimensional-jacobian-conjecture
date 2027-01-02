"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["minimal111","orderform111","integralshift111","edgejets111","missedterms111","fifth111","leadingpower111","weightmatrix111","targetshift111","certificate111","nonvanishing111","normalization111","solvequad111","firstroot111","checktop111","residualmap111","criticalrank111","leadcheck111","homogeneity111","startlinear111","twolayers111","leadingmatrix111","tenrows111","affineform111","highshift111","subterms111","qcoeff111","lowerdegrees111","remainfour111","consistency111","pairnumbers111","exactfalse111","gaugetest111","alternatelead111","overcomplex111","basecheck111","quadraticaudit111","firstblock111","specialexclude111","changecoords111","ptcoords111","ptorder111","limitp111","ptgap111","fixedrows111","firstdet111","firstsolve111","secondzero111","thirdpower111","interpolate111","minors111","integerdet111","ranks111","lift111","matrixproof111","matchproof111","zeroforms111","conditions111","returnp111","nextedge111","squarekill111","lowt111","recoverfirst111","twoheads111","affinegeneral111","fixadditive111","translateflow111","canonicalflow111","flowsecond111","nextorders111","homogeneous111","capsecond111","secondtail111","secondroot111","constraint111","translatecurve111","sixrows111","sixcheck111","conditionalgeneral111","valuationnext111"]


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
                if ".lean" in s or ".py" in s or re.search(r"\$[^$]{15,}\$",s):
                    yield r"{\raggedright "+inline(s)+r"\par}"
                else:
                    yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
