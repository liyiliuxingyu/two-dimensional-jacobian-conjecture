"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["revisit88","negativeaudit88","signaudit88","firstodd88","newcoordinates88","normalize88","triangular88","earliest88","liftfirst88","nonzerochange88","nohigher88","oddvanish88","twovariables88","closedeviation88","alllargea88","deviationcheck88","lowsetup88","missinghalf88","twosmallrows88","fivejump88","smallestbase88","negativefive88","generalnegative88","odddegree88","anyfirst88","improvedgrid88","presenthead88","forcedmultiples88","nineinput88","degreeone88","responsefour88","ninecontradiction88","evenresult88","highchecks88","rootscheck88","basischeck88","shortestfunction88","fifthunit88","rotdenom88","threeback88","reviewresult88","outerroot88","weightmetric88","lowdistance88","cubiccommon88","cubicgraph88","tracenorm88","cubicdisc88","branchlength88","degreeonegraphs88","fivelow88","conicgraph88","conicderive88","fourthchange88","conicresultant88","eightelliptic88","tracethree88","squareloss88","matrixeight88","factorcommon88","evaluationtwo88","residuecheck88","tracereproduction88","eightexclude88","pairheight88","traceformal88","monoidinclusion88","secondprimitive88","positivebound88","highercompanion88","smallthreshold88","fivecurves88","seventable88","minimalfive88","nodetest88","transversefive88","goodprime88","layercost88","generaltrace88","scope88"]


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
