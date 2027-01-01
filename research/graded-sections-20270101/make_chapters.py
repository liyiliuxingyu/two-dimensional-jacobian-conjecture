"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["heightone106","remainder106","firstsystem106","polesbasis106","shortterm106","shortperiod106","shortvalue106","parameterplane106","plainimage106","longvalue106","productlaw106","activerows106","crossfactor106","crossinterpolation106","lowquotient106","injectaxis106","reciprocal106","smallaxis106","polynomialchart106","nointegralpair106","planechart106","zerocurves106","finitepoints106","formorders106","detplane106","onefinitemiss106","inverseaxes106","selectedaxis106","missingmatrix106","incidence106","ordersrow106","pullpolars106","linearscale106","longjacobian106","shortscale106","shortleading106","shortintersections106","horizontalbudget106","horizontaldrop106","positivehorizontal106","infield106","invaluegroup106","finiteconstant106","singledirection106","nodeposition106","outerpower106","coefficientprimitive106","singlepole106","zerodifference106","exactorbit106","directnode106","formalone106","nonintegral106","integersector106","multipliers106","terminalmass106","allslices106","firstshort106","polynomialvalues106","firstcover106","straightweights106","straightlift106","shrunken106","universalpencil106","rationalfield106","lowerpole106","commonmodel106","divisibilitytree106","onecomponent106","uniquehorizontal106","closest106","thirdpath106","medianweight106","twoprimitive106","highvalues106","triplelocal106","everyroot106","twoedges106","splitchecks106","nextdivisor106"]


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
