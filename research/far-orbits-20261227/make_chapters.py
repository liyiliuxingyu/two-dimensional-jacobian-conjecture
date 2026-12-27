"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["affine52","factor52","collision52","length52","bound52","strict52","invariant52","derivative52","second52","allocation52","remainder52","line52","action52","cubic52","coincide52","unique52","inverse52","sextic52","roots52","denominator52","radius52","exponential52","reduction52","separation52","gap52","divisibility52","disk52","embedding52","orbit52","fixed52","logarithm52","residues52","primitive52","rigidity52","fields52","sparse52","unbounded52","crossratio52","growth52","integral52","primes52","frobenius52","distinct52","relative52","diagonal52","powers52","quotient52","powerfield52","exponents52","independence52","recover52","shortpower52","units52","initial52","rootslope52","shear52","forced52","homogeneous52","height52","phase52","relation52","normalize52","compatibility52","simple52","infinity52","secondlayer52","single52","eliminate52","tuples52","auxiliary52","traceleading52","nonzero52","three52","move52","determinant52","directions52","secant52","adjacent52","obstruction52","large52","general52","incoming52","descend52","path52","width52","index52","connected52","equality52","budget52","minimum52","interval52","transitive52","double52","threshold52","label52","smallindex52","cosets52","average52","fibres52","compress52","equivariant52","partition52","completion52","genus52","extension52","compare52","rank52","modules52","pair52","lowerbudget52","fixedpoints52","cyclemean52","halfsupport52","minimalnormal52","outer52","halfproof52","overlap52","correction52","valuation52","substitution52","samegenus52","elliptic52","total52","scope52","calculations52","formal52"]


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
