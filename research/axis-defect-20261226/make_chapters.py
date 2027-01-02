"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["plane49","perfect49","blocks49","comparison49","torsion49","flat49","elementary49","branches49","subsets49","submodular49","ordinary49","polar49","axis49","root49","parameter49","generators49","strict49","jets49","weights49","cusps49","inverse49","square49","six49","seven49","columns49","correction49","kernel49","groups49","grades49","characters49","triple49","quadruple49","ruling49","section49","chart49","infinity49","return49","bilinear49","polarcurve49","budget49","complement49","matrix49","totals49","polygon49","edges49","onlynear49","oneend49","identity49","zeros49","forced49","rankone49","smooth49","cut49","orbits49","twoarcs49","phases49","initial49","tails49","fulltree49","sixtree49","rows49","morse49","longshort49","descent49","longplane49","basis49","jetsaxis49","ranges49","triplecheck49","galois49","onebranch49","larger49","confluent49","allblocks49","permutations49","witness49","subsetcheck49","repeated49","sliceprime49","vanish49","binary49","ratio49","second49","separate49","evaluate49","differences49","general49","highbit49","direction49","highorder49","exactrow49","progression49","smallcases49","integer49","bounds49"]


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
