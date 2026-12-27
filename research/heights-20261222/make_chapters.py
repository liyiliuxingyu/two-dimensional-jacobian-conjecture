"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["setup41","groups41","approx41","circle41","linear41","monodromy41","unique41","graphs41","mixed41","symmetry41","sequence41","negative41","basis41","bound41","specialize41","allocation41","bidegree41","conductor41","chart41","residue41","ray41","exponent41","contact41","unigenerator41","wronski41","affine41","scope41","incoming41","small41","nodes41","split41","gap41","square41","order41","overlap41","stabilizer41","forced41","uniqueaxis41","layer41","equality41","lastvertex41","simpleroot41","axisdegree41","seven41","boundtable41","reverse41","extras41","weights41","cutoff41","index41","estimate41","nine41","tree41","charts41","uncut41","change41","common41","trace41","average41","tworoot41","integral41","lowdegree41","matrix41","elimination41","stronger41","contrast41","antisym41","firstmoment41","divisors41","shortage41","strict41","joint41","initial41","involution41","oddpart41","laurent41","evenform41","topform41","lowest41","realshift41","positive41","arbitrary41","bracket41","minimum41","shortcubic41","extremum41","quadratic41","centered41","polecase41","propagate41","interval41","cone41","volume41","reinsert41","critical41","gcdlist41","stopnode41","shorter41","limitcase41","reversepath41","survivors41","twelve41","totaldegree41","smalltarget41","stricttable41","sixroot41","fiftysix41","loworbit41","localbound41","saturation41","audit41","phases41","checks41","limits41"]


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
