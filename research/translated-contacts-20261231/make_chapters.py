"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["setup84","constantpiece84","ramcompare84","localprojection84","nonidentity84","shiftinteger84","jointidentity84","testshift84","allshifts84","uniformlower84","constantlimit84","threeends84","shiftchecks84","twovalues84","polarfinite84","infinitypolar84","polarlength84","onlynodes84","thirdvalue84","exactpairs84","polartests84","matchinggraph84","thirdintersection84","balanced84","twopullbacks84","targetend84","sourceends84","primfibre84","twoloops84","normalcoefficient84","axisgcd84","freehorizontal84","noisolatedpair84","neck84","sidecolor84","parallelmarks84","integralbasis84","matrixunit84","oddflip84","mismatched84","outeraction84","endsystem84","bidisk84","cabling84","covertrace84","torustrace84","centerpieces84","linearwords84","shortletters84","fillpiece84","rectangles84","flatgrowth84","tree84","checkwalk84","checkbound84","secondend84","opensupport84","individual84","globalset84","residualcheck84","fromblocks84","lowerblocks84","midneck84","connectedbranch84","saturation84","alldegodd84","gridhalf84","gridorbits84","wholemonodromy84","weierstrass84","twodiscriminant84","quarticsurface84","exactaxes84","equalthm84","checkgrid84","checkcubic84","comparison84","unitobstruction84","withdrawal84","continue84"]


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
