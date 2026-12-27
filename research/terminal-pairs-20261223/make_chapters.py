"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["input47","actual47","scaled47","firstgap47","distinct47","orders47","remove47","half47","regular47","common47","injective47","nonzero47","short47","divisible47","scaledindex47","extra47","twoscales47","frequency47","smallq47","period47","uniform47","heights47","openinterval47","witness47","bounds47","explicit47","many47","subgroup47","moments47","total47","confluent47","missing47","symmetric47","asymmetric47","forcing47","radial47","allends47","smallprimes47","density47","shorter47","primitive47","sharp47","both47","early47","lattice47","transfer47","coefficient47","two47","firstpole47","valuation47","recursion47","reciprocity47","complete47","fourth47","inverse47","bilinear47","vaughan47","distributed47","finite47","twomillion47","precision47","shortprefix47","primepower47","choose47","countprime47","product47","whole47","lift47","projected47","slices47","periods47","repeated47","columns47","binary47","descent47","criterion47","rotated47","threefactors47","touch47","expansion47","cubic47","crosscheck47","bigprime47","finitecheck47","mixed47","layers47","pairings47","residue47","otherperiod47","audit47"]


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
