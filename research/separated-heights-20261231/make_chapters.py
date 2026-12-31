"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["selection86","rounding86","rotations86","trichotomy86","boundarybasis86","oneaxis86","unbranchedaxis86","overlap86","blocktest86","pieces86","criticalcount86","orderequality86","regular86","mixedorder86","mixedrigidity86","facecheck86","bypass86","visible86","lowroot86","bothbases86","normmark86","ordinarycontact86","ordinarydelta86","zerointersection86","gapinput86","twolines86","transfer86","scaledleading86","fibreform86","normalderivative86","normalvalues86","samplecubic86","ringdegrees86","jumpdegree86","minpositive86","gaps86","leastintersection86","equalitybound86","lowfunction86","parity86","nested86","smallroot86","baseplane86","transport86","twobase86","commonfamily86","commonjacobian86","integrallayer86","degree2test86","reverse86","endexceptions86","pairrotation86","precision86","manyphases86","thirdphase86","cubiccase86","independentcubic86","modelthree86","allquadratics86","samekeller86","ordinarypair86","coefficientchecks86","criticaltests86","limits86","onecone86","sameplane86","peripheral86","exceptionals86","manycenters86","earlier86","projectiontail86","firstpart86","filledclusters86","newweights86","weightedcount86","onlypositive86","positiveroot86","threevalues86","narrowresult86","opensplit86"]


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
