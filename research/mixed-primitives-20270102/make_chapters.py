"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["mixedinput110","rootchoice110","atfinite110","infinity110","mixedform110","cyclicform110","orderatroot110","lowbound110","threeorders110","cancelpair110","onelimit110","rootratio110","polecost110","cubicspecial110","singlelow110","mixsquare110","lowequality110","atone110","mixreview110","scalarlog110","fourhigh110","lackconstant110","lowsecond110","valderiv110","remainderc110","quarticmatrix110","degreeeight110","extraquartic110","alternative110","mixedresult110","circlederiv110","lowmasses110","splitter110","centerresidue110","residueineq110","exactatlow110","refinelow110","powerloss110","boundedmix110","comparisons110","singlechart110","xyregular110","xdegrees110","xposweight110","xlift110","reversecenter110","uniqueinvert110","lowchart110","qshape110","qdegree110","qtop110","qsection110","xsection110","reciprocdifferential110","diskcheck110","weighttable110","chartaudit110","tilting110","leadingidentity110","jaclinear110","approachq110","cubicpoly110","qratio110","inverseratio110","targetpoly110","thirdjac110","ddegree110","thirdedge110","mixedleading110","compression110","cubicroots110","valroot110","coefficientrec110","recoverx110","smallweight110","straightzero110","singularchart110","doubleproof110","thirdaudit110","conjectureexit110"]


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
                if ".lean" in s or ".py" in s or re.search(r"\$[^$]{15,}\$",s):
                    yield r"{\raggedright "+inline(s)+r"\par}"
                else:
                    yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
