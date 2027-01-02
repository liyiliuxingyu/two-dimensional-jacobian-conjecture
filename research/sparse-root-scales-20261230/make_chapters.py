"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["sparsity78","normalization78","twoexpressions78","exacttail78","powerlimit78","smoothdiscrete78","abstractlimit78","exponentialsum78","growth78","logderivative78","inverse78","inversebound78","jetsup78","representative78","scaledlimit78","discretetest78","residuetest78","sparsebound78","fewterms78","inversetheorem78","multipleroot78","firstnegative78","auditanalytic78","auditweight78","exponents78","relationmatrix78","cramer78","firstgap78","monomiallean78","semigrouprank78","detdivides78","gaprate78","blocks78","localbasis78","delays78","tailblock78","polygrowth78","weightpolynomial78","longquotient78","labeledalgebra78","frozen78","polynomialinverse78","globalbound78","limits78","extraequation78","extracolumn78","translated78","normalvectors78","delayedlaplace78","rankcriterion78","toporder78","singlepositive78","twopositive78","commonquadratic78","resultants78","linearbase78","smallcases78","extremelabels78","integerline78","geometriclabels78","multiplier78","factorialline78","rootdisc78","anglebounds78","anglecontradiction78","five78","complexproof78","closednegative78","risinglean78","directangle78","anglelean78","linearcover78","linearcovermore78","quadraticcover78","quadraticmatrix78","linearrankone78","signchanges78","sixsparse78","auditblocks78","nextgroups78"]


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
