"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["setting57","projection57","manypoints57","polebudget57","smallweight57","smallremainder57","reverse57","translation57","relation57","jacfactor57","excludeone57","gridextension57","division57","quotient57","residueheight57","spectrump57","moreweights57","firstjump57","leadsymbol57","gradedproduct57","endgap57","degreefive57","interpolate57","equalcounts57","quadratic57","tailnormal57","singlepole57","jacdivisor57","balancedend57","ranktwo57","rankend57","cubiclink57","cubictags57","newscale57","zcurve57","canonical57","zgenus57","saturation57","saturatebound57","topspaces57","carrylabels57","oneatinfty57","prefixpair57","onecenter57","puncture57","sweep57","columns57","sweeplocus57","mixedcolumns57","pluscolumn57","shareddivisor57","resonance57","minuscolumn57","degreesweep57","sweepend57","indexcover57","arbitraryindex57","singlecritical57","lastcolumn57","torusend57","oneaxis57","pointgenus57","pointsemigroup57","cubicmodel57","smoothmodel57","modelbounds57","modeltops57","modelshifts57","modelequivalence57","quotientchart57","finitecompletion57","rootcover57","firstaxisphase57","secondaxisphase57","primitiveaxis57","quotientrigidity57","localnorm57","movingblocks57","fourblocks57","simplepoleblock57","onegroup57","inversejet57","traceshift57","companiongap57","quadraticmark57","realzeros57","phasecompare57","phasebound57","parityaxis57","rationaldual57","projectiveunit57","divisorfan57","twocolumns57","projectivefibre57","projectivenegative57","multiplepoles57","equaldens57","nomarkedroot57","twopolesonly57","factorfinish57","offcentre57","onezero57","degreecomplement57","twoexceptional57","linearincidence57","exteriorincidence57","incidencedegree57","familytheorem57","powerlines57","powerexterior57","powerpencil57","parallelpencil57","secondderivation57","severalpoles57","finalaudit57"]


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
    # Per-chapter display layout for the print edition.
    if name == "quotientchart57":
        assert r"m=W+d,\qquad" in source
        source=source.replace(r"m=W+d,\qquad", r"m=W+d,\\",1)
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
            title = s[2:].replace("路线 A｜", "").replace("C6　", "")
            title_tex = inline(title)
            if "$" in title:
                assert "$s$" in title
                title_tex = r"\texorpdfstring{"+title_tex+"}{"+inline(title.replace("$s$", "s"))+"}"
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
                yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
