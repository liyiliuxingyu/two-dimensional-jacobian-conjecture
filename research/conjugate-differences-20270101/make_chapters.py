"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["traceaudit104","derivativeaudit104","fullcycle104","periodicspace104","kernelroots104","kernelmate104","fourierperiod104","inversefilter104","divisorwitness104","inverseresidue104","compositecontrol104","wronskianbasis104","wronskianinf104","wronskianfinite104","wronskiansum104","finitecriterion104","longdelay104","directfactors104","finiteaudit104","differentroles104","discbase104","localcharge104","rectangularheight104","discvariation104","sourcecore104","threshold104","peakorbit104","lowheight104","innerprofile104","innersum104","corevariance104","transferloss104","costpolynomial104","doubledrange104","genusversusdegree104","allheight104","auditpair104","artificialprofiles104","heightformal104","nextintegral104","allneighbours104","areaidentity104","quadraticarea104","sharperdegree104","pairrise104","pairarea104","sharpconstant104","losscoefficient104","orbitweight104","worstmultiplier104","sumofsquares104","triplerange104","profiletest104","profilereport104","beyondtriple104","earlybranch104","singlepositive104","separatedcriterion104","adjacentmass104","adjacentexclusion104","nextresidue104","simplefull104","outercandidate104","outerinteger104","doubleline104","adjacentdouble104","rotationplusfour104","rotationindependent104","outeruniform104","firstfour104","doublefour104","allhighfour104","innerfour104","forbiddeninner104","uniquefour104","firstbreakfour104","twosimple104","doubledfull104","largefour104","splitfour104"]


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
