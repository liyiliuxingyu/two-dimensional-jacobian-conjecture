"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["setting95","exactpreimage95","orbitcounts95","cutratio95","orbitm95","signatures95","uniqueprimitive95","allblocks95","twoblocks95","tests95","firstlost95","earlycentral95","positivecuts95","movingcollar95","deviation95","levelset95","keptcore95","reachinfty95","insideone95","cutformula95","annularlabels95","countjump95","deficit95","forcednodes95","rootlevel95","matchboth95","massgap95","deficitcheck95","lastchild95","lastmonodromy95","coprimeorder95","sphererank95","reducedcolumn95","terminaldegree95","endbijection95","noimmediate95","descendants95","localized95","localcheck95","heldscale95","twolattice95","torusends95","nodestate95","nodebase95","liftnode95","nodeorbit95","passshift95","passcover95","markedcount95","markedimage95","orbitratio95","endpointlifts95","zeropoles95","composite95","onlyone95","entryheight95","lowerweights95","lowerpolynomial95","genuine95","phasecheck95","derivativepower95","latticechecks95","levelmatch95","levelmatchin95","projectedlength95","firstexcess95","largeroot95","retainedtest95","growththree95","otheruses95","terminalfactor95","allconjugates95","generates95","horizontaldegree95","polynomialfield95","tracepair95","uniqueaxis95","firstpole95","lowestlost95","entrynext95"]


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
