"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["quarticsetup82","leadingunit82","koperator82","thirdcolumn82","residuecolumn82","infinityrows82","leadingpair82","lowrows82","eliminatefree82","cubicnorm82","fourresultants82","weightedreverse82","truncatetoep82","liftspecialization82","fourconclude82","thresholdfive82","weightedcenter82","highquadratic82","bottomlinear82","homogeneousrank82","twosmaller82","fifthremainder82","firstsaturation82","thirdsaturation82","eightmatrix82","joinidentity82","joinrank82","thresholdseven82","seventhstart82","seventhvariables82","rowdivision82","seventhrank82","firstoverlap82","comparecolumns82","finaloverlap82","seventhexclusion82","coupledproof82","input82","fivecoeff82","cubparam82","sqparam82","lastpoly82","planecoords82","planewedge82","pointbarrier82","pairlean82","rootcondition82","gcdcondition82","allrank82","hole82","rankcount82","constantcol82","anyres82","generalt82","residualform82","solvers82","shiftback82","topgeneral82","anydivision82","octstart82","octrecur82","octhigh82","octmat82","octfive82","octreturn82","octrows82","octred82","rowlift82","octfour82","octalpha82","tworootlift82","octsix82","octsixend82","octseven82","octprojection82","powers82","sevenend82","consttrace82","fourorders82","resmoments82"]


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
