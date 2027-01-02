"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["twoangles79","activeline79","factorialline79","excessmass79","laguerre79","gapbound79","spacing79","spacinglimit79","logmod79","fivefunctions79","rollefive79","rootcheck79","curvature79","alternations79","signproblem79","labelling79","central79","momentfour79","sqrtidentity79","labelcounts79","rowsmall79","induction79","signchecks79","leadingdeg79","supporttest79","boundary79","secondterm79","twoconstant79","quadraticagain79","centerreview79","centernormal79","quarticcurve79","reducednumerator79","exactlength79","smallcubic79","fourdenom79","exceptiondrop79","ordinaryshift79","thirddivdiff79","rescheck79","leanbound79","criticalimage79","fixedcoordinate79","stationary79","primitive79","gluing79","openplane79","scalarbranch79","evendata79","finiteend79","scalardirection79","properness79","onecurve79","fibers79","finitepoles79","fiberdegree79","transpositions79","rhcheck79","compstatement79","weightfiber79","projection79","farseries79","closequintic79","closechanges79","traceone79","oneclosegroup79","fartraces79","slots79","weightedjets79","whichvisible79","lastslot79","newtontrace79","shortcomponent79","complement79","onecomponent79","checkprojection79","twoaxes79","checkingtrace79","auditpoints79","overview79"]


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
