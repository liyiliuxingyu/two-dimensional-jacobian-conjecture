"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["moments43","atmostone43","fifteen43","straightline43","twentyeight43","twentyseven43","eightgroup43","quintic43","switchroots43","earliest43","pairmoment43","twoconjugates43","transport43","conflict43","exactrange43","equalpower43","oddfactor43","regularroot43","squaretest43","bothways43","integralgenus43","twoforced43","commonchart43","eightyfour43","twosmall43","genusbound43","threescales43","reverseroot43","monomial43","fiveend43","onepart43","fivejets43","longjet43","twotriples43","secondcut43","adjacentterms43","eighteen43","octparabola43","inverseline43","octbranches43","octlayers43","octaudit43","quadraticjac43","sandwiched43","zeromoment43","movingfactor43","twoends43","fourteen43","splitcone43","eightynine43","onepole43","eventerminal43","firstaffine43","fivecoeffs43","fourthcenter43","ninety43","threeorders43","resonance43","twochains43","cubicroots43","sparseform43","linearderivative43","arbitraryorbit43","otherend43","firstslope43","noslope43","shiftindex43","sevendistinct43","checks43","logic43","replayguide43","next43"]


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
            yield s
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
            title = s[2:].replace("路线 A｜", "").replace("C6　", "")
            yield r"\chapter{"+inline(title)+"}"
        elif s.startswith("## "):
            yield r"\section{"+inline(s[3:])+"}"
        else:
            if s.startswith("- "):
                s = "* " + s[2:]
            if s.startswith("* ") or re.match(r"^\d+\. ", s):
                yield r"\par\noindent " + inline(s.replace("* ", "· ", 1) if s.startswith("* ") else s)
            else:
                yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
