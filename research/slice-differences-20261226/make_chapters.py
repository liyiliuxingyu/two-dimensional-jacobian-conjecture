"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["input48","slices48","identity48","large48","finite48","additive48","product48","pole48","sets48","order48","axis48","exact48","rectangles48","powers48","weights48","forbidden48","third48","double48","integer48","negative48","steps48","four48","shortest48","check48","theorem48","square48","down48","fullheight48","geometry48","curves48","pairing48","lattice48","conductor48","defect48","thick48","transversal48","quotient48","companion48","initial48","primary48","conjugates48","rotations48","arcs48","contact48","checkarc48","sixth48","clusters48","bridge48","descent48","levels48","phases48","exhaustion48","period48","cycles48","other48","productphase48","shorter48","auditlocal48","compare48","inverse48","recover48","sixchart48","sevenchart48","mixed48","mixedeven48","fibers48","crossrow48","progression48","factorbound48","exceptions48","automorphism48","invariant48","avoid48","nonconstant48","lastrow48","independent48","unbounded48","denominator48","auxiliary48","mixedproduct48","ratio48","primes48","residual48","bounded48","proportional48","refined48","pruning48","certificates48","range48","boundary48"]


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
