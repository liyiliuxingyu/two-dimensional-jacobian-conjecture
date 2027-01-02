"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["joint80","ordered80","secant80","jointbound80","labelchecks80","verticalagain80","degreeagain80","stationary80","errorwindow80","filteragain80","shortfactor80","localinput80","integralroots80","selfbranch80","threezones80","lowercontact80","highercontact80","localformula80","contactaudit80","tangentpair80","matchingtangent80","cyclicinput80","wholeloop80","normalleading80","cyclicnormal80","selfsign80","othersign80","manyaxes80","paritycurve80","discsquare80","finiteandend80","discformal80","towerdisc80","quotientcusp80","axescheck80","fullram80","euleragain80","deltatotal80","axisdivisor80","scalarbudget80","tangentelim80","tangentdegree80","localdrop80","imagegroups80","fourwronskian80","wronskianend80","wronskianzero80","wronskianram80","stationarytail80","clustercount80","manycoincidences80","zerogain80","testwronskian80","evensetup80","halfpower80","primitiveeven80","centercount80","outerscale80","centeredH80","earlygaps80","lategaps80","thirdcenter80","evencensus80","boundedroots80","fullcount80","leadingpsi80","conductorends80","poleledger80","evensample80","nogiant80","evensimpletrace80","clustertrace80","slotsquadratic80","allmiddle80","normouter80","sqrtdefect80","sqrtvisible80","outerforced80","outeraudit80","auditnext80"]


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
