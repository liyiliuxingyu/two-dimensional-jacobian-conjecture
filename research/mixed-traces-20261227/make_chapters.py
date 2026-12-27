"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["sharedweight51","tangent51","trace51","mixed51","second51","moments51","counts51","constant51","cyclic51","prime51","local51","grouping51","twosets51","simple51","later51","realized51","source51","weighted51","functions51","tables51","forms51","cover51","free51","regular51","dual51","support51","distinct51","residue51","last51","primitive51","index51","repeat51","rotation51","invariants51","limits51","forced51","loss51","change51","transverse51","supportbounds51","inverse51","other51","overlap51","boundary51","sharpen51","fixed51","auxiliary51","difference51","restriction51","indecomposable51","twoorders51","norm51","theorem51","short51","weaker51","wedge51","sheet51","block51","stabilizer51","alternating51","pairs51","sumshifts51","relative51","lifted51","allnodes51","prefixes51","values51","transfer51","countsagain51","separate51","consume51","critical51","rigid51","orbitinput51","divisible51","fixedpath51","shortest51","oneaxis51","regularpolygon51","recover51","boundarycircle51","nestedcycles51","assemble51","treecycles51","coarsened51","necessity51","sufficient51","fine51","quotient51","localgroup51","globalimage51","kernels51","isolate51","augmentation51","synchronize51","audit51","valuations51","formal51","exact51","computational51"]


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
