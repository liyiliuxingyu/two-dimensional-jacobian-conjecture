"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["entry113","smallprime113","compressionfive113","compressedone113","puregap113","largestweight113","gonedegree113","nootherpoints113","oneclass113","pointtable113","inversetruncated113","allclasses113","finitealgebra113","frobenius113","systemcheck113","fourroot113","scaledmap113","normalizeconstant113","affineweight113","nextlow113","linearstart113","congruestep113","coleading113","linezero113","fixedpower113","inversez113","partialspec113","sourcebasis113","twiceexpand113","comparep113","leadingcolumns113","trimcolumn113","highestonly113","ansatzlayer113","locations113","freeunfixed113","equationorder113","rowsets113","sixsolves113","pivotinput113","unitalgebra113","packedproduct113","columnsfixed113","powersumcondition113","residualpolynomials113","lastseven113","normdet113","productlarge113","parameterszero113","impossible113","scaledproof113","frombase113","geometryresult113","limitaudit113","independentq113","directtest113","highestblock113","qsample113","interpolate113","checksix113","extraold113","exactcorrection113","fastdivision113","listcheck113","generaljac113","auxseries113","recovered113","inversepair113","degreeceil113","triangularbasis113","powertwo113","kernelbasis113","rowdimension113","residuedual113","omitfirst113","logkernel113","highterm113","countslots113","futurelayers113","generalnext113"]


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
