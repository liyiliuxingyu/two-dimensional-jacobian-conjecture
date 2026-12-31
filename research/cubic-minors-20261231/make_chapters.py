"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["tracedual90","dualdenominator90","conductor90","lengthcheck90","squareprojection90","adicbound90","weightedsections90","cubicsetting90","criticalzeros90","twoweights90","fourcolumns90","cancelthird90","nonzero90","degreeformula90","sixbound90","parameterentry90","smallmultiplier90","leadingz90","twobranches90","twomultiples90","minorcheck90","pairedcubic90","symmetricdifference90","fourdifferences90","offdiagonal90","mixedcoefficient90","residuesum90","multiplepolar90","scalarlemma90","smallq90","doubleline90","generaldegree90","pairedchecks90","intersectionthree90","ramifiedgap90","embeddedbase90","remainder90","pullbackpolar90","detweights90","polyminor90","topratio90","returnerror90","ratioexcluded90","constantcase90","fivevectors90","vectorseries90","constantrow90","nextvectors90","firstloss90","secondloss90","zweight90","sixindependent90","directlarger90","directcoordinate90","constantnonzero90","dicksoncomparison90","cubepower90","shortderivative90","cubicgap90","semigroupthree90","threeedge90","rankfailures90","derivativechecks90","formalcenters90","binomialroot90","otherresidues90","joinedresidues90","residueclasses90","leastdegree90","baseverify90","pencil90","infinitepairs90","localpairs90","sumcritical90","threecurves90","zeropencil90","smallcliques90","hessiannorm90","exactslopes90","scope90"]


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
