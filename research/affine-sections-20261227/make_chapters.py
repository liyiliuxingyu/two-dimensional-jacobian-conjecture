"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["data53","uniqueness53","comparison53","linear53","projection53","first53","late53","tangent53","remove53","radical53","poles53","restore53","rescale53","lowvalue53","field53","lambda53","invariant53","descent53","resonance53","errors53","shear53","algebra53","units53","range53","six53","rational53","special53","initial53","origin53","forced53","resultant53","vertical53","normalization53","conductor53","double53","node53","pullback53","plane53","partial53","diagonal53","allocation53","fixed53","orders53","losses53","differences53","far53","joint53","primitive53","projections53","near53","discriminant53","subtract53","unified53","critical53","disjoint53","cost53","singular53","power53","traceideal53","weight53","resvertical53","quotient53","fiber53","adjacency53","generator53","normal53","compare53","divisor53","common53","matched53","restriction53","threshold53","fifth53","sheets53","four53","sixth53","bezout53","rounding53","height53","acyclic53","strict53","limits53","disks53","newton53","negative53","lift53","derivative53","grids53","repeat53","denominator53","basis53","circulant53","cases53","effective53","several53","distinct53","normalblocks53","monotone53","linearorder53","smallprime53","oddprime53","faithful53","outer53","centralizers53","labels53","separate53","orderbound53","vector53","centralorbit53","powermean53","five53","exchange53","cycle53","subsets53","nontransitive53","transitive53","boundary53","stabilizer53","product53","twokernels53","ratio53","excess53","classes53","charges53","tight53","recurrence53","counts53","audit53","formal53"]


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
