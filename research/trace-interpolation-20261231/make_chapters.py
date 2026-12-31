"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["auditentry89","allnoise89","latemark89","recenter89","exponenttable89","uniformfirst89","directouter89","twophases89","twocoeff89","smallodd89","adjacentpair89","lowlinear89","upperchoice89","beforedeparture89","lastrotation89","firstoddtrace89","nodegenerate89","upperchecks89","jointrow89","emptyhead89","forcedpair89","threeoffsets89","exactaxis89","axischange89","invertresponse89","fourthshift89","thirdodd89","smallfive89","auditresult89","polarsetup89","polarlagrange89","polaralgebra89","polarmoment89","polarweight89","criticalremainder89","squarepolar89","polarslope89","fiveslope89","branchtwice89","slopeconstant89","slopeconflict89","finitecases89","exceptionalrep89","exceptionsum89","exceptlinear89","lastsix89","fullvector89","threequotients89","constantrank89","dicksonform89","dihedralram89","kummerlift89","laurentpair89","dicksonend89","affinechange89","affinerows89","threepolynomials89","specialline89","specialthree89","universalpull89","universalbounds89","characterrec89","shortouter89","thirdrow89","independentend89","sharpclassification89","polarreview89","onebranch89","fixedsections89","nodallayer89","endswithpunctures89","polynomialends89","endbudget89","contactindex89","ordinarygenera89","simplecontacts89","outerannulus89","commonword89","mixedgap89","scope89"]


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
