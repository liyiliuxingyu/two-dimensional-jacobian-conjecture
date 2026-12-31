"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["valuationaudit97","specialization97","formalreview97","cutreview97","finitecontact97","sumcontact97","costperaxis97","orientedgerm97","twoorientations97","coefficientimage97","projectivenormal97","varyinglift97","oneboundary97","boundaryline97","regularopen97","openinclusion97","basefield97","verticalhyperplane97","selfdegree97","exceptionalcycles97","boundaryadjacent97","polematrix97","positiveboundary97","affineopen97","negativeone97","threeweights97","extendcoeff97","contractcriterion97","ordinarylong97","ordinaryvertical97","ordinaryimage97","ordinaryextension97","localdegree97","scalarquotient97","leadingsection97","infinitysmooth97","twosingular97","planebasis97","targetchart97","zerosingularity97","matrixmod97","relativepolar97","degreeinequality97","equalitymap97","cyclicboundary97","onepairgap97","completeclass97","vanishorder97","firstnormal97","minimalpolar97","quarticbranch97","tangentfamily97","uniquedual97","deckfixes97","nogapone97","lineconic97","rationalcubic97","planechart97","strictminimal97","pairindex97","dualdegrees97","criticalprojection97","conicdual97","rationaltangents97","nodeone97","nodetwo97","cuspsplit97","cusppolynomial97","weighttwothree97","areafactor97","triplelocation97","cuspweight97","uniqueroot97","cuspnormal97","cuspchartorder97","twopolelemma97","halfexception97","excludeone97","tests97","limits97"]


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
