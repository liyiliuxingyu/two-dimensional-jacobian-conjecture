"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["threefold105","centralwidth105","momentcorrection105","tiearithmetic105","freelift105","doublebasis105","nontied105","typereduction105","areaexact105","commonarea105","pairedroot105","meanprecision105","pairedproduct105","boundonpaired105","paireddivided105","pairconclusion105","multipleclusters105","manyproduct105","manydivided105","manyconclusion105","thirdorder105","centralinteger105","innerthird105","thirdconclusion105","diskspace105","localdenominator105","localnecessity105","jetspace105","confluentdet105","orbitdescent105","localvolume105","globalconditions105","zerowidth105","zeroorbit105","positiveperiod105","globallattice105","fiberlifts105","diskinterpolation105","shortroot105","latticecheck105","strictselection105","strictcapacity105","weightedrows105","nearestpoint105","rationalweight105","extension105","symmetrichilbert105","initialdegree105","positivejumps105","weightinject105","trianglecount105","jumpindex105","sharpergcd105","indexdefects105","slotspecial105","boundaryfiber105","evaluatezero105","evaluatehigher105","unitcapacity105","generatorcheck105","repeatselection105","exchangeequality105","equilibrium105","weightedpole105","localquantitative105","capacityenergy105","leadingbudget105","saturated105","minimalfull105","differential105","genusidentity105","normalizeddisc105","orbitcost105","upperhull105","integralboundary105","localsharp105","normalizedunit105","chordgap105","rationalpencil105","nextgeometry105"]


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
