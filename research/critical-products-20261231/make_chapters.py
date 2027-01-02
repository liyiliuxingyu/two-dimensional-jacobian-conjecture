"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["constantcase92","localram92","fewvalues92","excludehigh92","oddroots92","pellfactor92","onevalue92","shortagain92","criticalfraction92","criticalpairing92","finitetraces92","lowspace92","twolowrows92","vandermonde92","smallpoles92","endweight92","weightrows92","squareend92","largedend92","sevenagain92","minimalring92","rankrecheck92","rankmissing92","topresidue92","divcheck92","pairminimum92","qtworeduction92","petals92","inversepetal92","linearq292","scalarcritical92","allpowers92","smallouter92","cubicgaps92","secondgap92","singleroot92","firstwrongclass92","cubicalternate92","quadraticresult92","cubicchecked92","errorlength92","firstgap92","highersteps92","basesparse92","relativeauto92","lowerslope92","actualm92","alldouble92","reversemoment92","forcecurve92","criticalid92","triangularid92","constantp92","quarticfamily92","tilthigher92","formalbranch92","rationaloperator92","noformalpoly92","nearupper92","operatorcheck92","shortlayers92","layercalc92","fortycases92","insideoutside92","windagain92","transporttest92","fixedlift92","exactpairs92","strongblocks92","overlapquotient92","singletoquot92","entirequot92","saturatedtree92","childmeet92","otherlifts92","cosetbalance92","prefixcost92","twodown92","allfirstnegative92","scope92"]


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
