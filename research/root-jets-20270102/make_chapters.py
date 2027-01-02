"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["hypothesis109","othermean109","inversechange109","affinecenter109","orbitcubes109","jetoperator109","extracoefficients109","firsttwo109","jetproblem109","jetbinomial109","binomialrank109","fullcount109","impossibleaction109","secondproof109","coefficientorders109","degreecheck109","sharpwidth109","smallestquartic109","orbitobstruction109","jetchecks109","threevalues109","inversevalues109","lowermoments109","imagecolumns109","tworanks109","quadraticscale109","cubicpair109","liftinghigher109","remaininglift109","jetcondition109","shortthreshold109","thirdfunctional109","fourthcompatibility109","polynomialfive109","exactresultants109","integeridentity109","overflowcheck109","cubicconclusion109","secondcheck109","degreeaudit109","adjacentvalues109","sharedprimitive109","lowexception109","linearnumerator109","fixedcharacter109","rationaldata109","interpolating109","squarepole109","wronskian109","totalderivative109","onlyboundary109","nonstrict109","zerolow109","neutralvalue109","higherorder109","centralrelation109","highershift109","denominatorcheck109","formalspan109","compareoutputs109","sexticcase109","formalrecursion109","wcoeff109","cubicresidue109","weightedentries109","testfortynine109","primitiveproof109","exactbasis109","thirdtest109","heavynull109","zerofirst109","normalsecond109","thirteengap109","lastcubic109","leftover109","rotationsix109","costbound109","consistency109","dependencies109","finale109"]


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
                if ".lean" in s or ".py" in s or re.search(r"\$[^$]{23,}\$",s):
                    yield r"{\raggedright "+inline(s)+r"\par}"
                else:
                    yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
