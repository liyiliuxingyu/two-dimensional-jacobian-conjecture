"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["oneleft94","finitecost94","sharedcubic94","outsideparameters94","slicetogether94","innerpieces94","beforepositive94","firstprojection94","outerbudget94","rultwo94","rulall94","generalstop94","twocanonical94","verticalinertia94","minimalresolution94","allcritical94","earlyconnected94","oneorbit94","oneorbitcost94","wholepullback94","activeorthogonal94","lowerall94","onesign94","twosign94","oneunit94","strictdescend94","strictboundary94","singlemarktrace94","strictselected94","commonone94","oneexternal94","samepairs94","alignedpairs94","blockcost94","noblocks94","outerrotation94","clockwisesign94","treepowers94","rotationinside94","dropinteger94","annulusreturn94","projectturn94","onefullturn94","noprimitive94","outeronly94","wholephase94","selectedgroups94","minlift94","allmarkers94","groupsapart94","verticalorder94","squaregroup94","satupper94","sumweight94","removeaffine94","fractional94","fracnormal94","reviewgroup94","zeroalso94","suffixnonpos94","suffixtransport94","suffixstart94","lastorbit94","lastgroups94","signedcut94","chaincost94","weighteddegree94","lastbound94","lastfloor94","onescale94","innerconstant94","periodtypes94","positiveouter94","numone94","translations94","positivejump94","noequal94","singleperiod94","arithexample94","endpoints94"]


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
