"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["inputsplit114","eulerbracket114","normalizedjet114","formpower114","frobpower114","parallelgrad114","eulertrace114","leaddrop114","nogap114","oldsolution114","fixedreverse114","splitinput114","descentq114","firstcancel114","returnedright114","upperpair114","sumaut114","olimits114","independentrows114","nextchar114","caseform114","integerweight114","orbitmap114","rootcycles114","frobgroup114","realfield114","rootnormalize114","chartparameters114","mapweight114","jacpositive114","directorder114","invertformula114","lowweight114","smallrows114","systemorder114","selectblocks114","productentries114","sextuples114","constantseven114","quarticproof114","hencerank114","nonzeroone114","degreeeleven114","edgeinvert114","independentfull114","recompute114","reverseblocks114","compareold114","threebridge114","repetitions114","proofvector114","locallift114","weightedzero114","sparsezero114","targetcondition114","result1912114","conditionk3114","sampleaudit114","derivativeunits114","residualentry114","branchscope114","coefficientzero114","basecoefficient114","partialjac114","lowerterms114","criticalpole114","topconstant114","secondtarget114","together114","lowerhigher114","strongbound114","comparisonq114","excludedrare114","skipap114","limitatv114","originissues114","residuesfree114","futuremethodopen114","chartborder114","continued114"]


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
