"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["testcurve50","source50","cutoff50","leading50","norm50","ends50","limits50","finite50","infinite50","ratios50","prefix50","residue50","vertical50","double50","full50","three50","localchart50","inverse50","labels50","gcd50","powers50","cancel50","twice50","orbit50","component50","product50","coeff50","equal50","testsection50","sectionorder50","kernel50","vectors50","positive50","scalar50","denominator50","majority50","potential50","bound50","falling50","occupied50","mass50","response50","principal50","minimum50","masscount50","lifting50","rationaldepth50","centers50","nested50","proportions50","average50","numbers50","phases50","periods50","binary50","laboratory50","explicit50","zero50","descent50","total50","integral50","valuation50","unit50","radius50","rankone50","tied50","primitive50","poleorder50","tangent50","farorder50","excludee50","excludeb50","global50","disk50","separate50","determinant50","remainder50","collect50","affine50","involution50","algebraic50","twotails50","logder50","disks50","quadratic50","integrality50","coefficient50","conic50","common50","parity50","both50","traces50","firstmoment50","degrees50","rouche50","alternate50","resultant50","checks50","earliest50","distinct50"]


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
