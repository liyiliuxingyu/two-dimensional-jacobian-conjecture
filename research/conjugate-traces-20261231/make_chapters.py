"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["reviewmotion96","phaseclass96","loopindex96","returntransport96","jacorder96","bounddivisor96","weightpair96","cornerpair96","cornersubgroup96","horizontaledge96","firstcorner96","verticalfield96","verticalresidue96","residuetower96","residuefactor96","firstnonconstant96","powerfactor96","rootformula96","polynomialboundary96","rationaltest96","dependentpair96","lowcritical96","norational96","criticalvalues96","criticalcyclic96","criticalorbit96","depblock96","fixcorner96","linearcorner96","linearinvariant96","residuetest96","finestdisk96","countordinary96","projectionordinary96","retainedfine96","deepreturn96","deepdivisors96","lossformula96","limitedzeros96","axisaffine96","allrootsnorm96","singledisk96","ordinaryend96","paramends96","denominatorlead96","twodegrees96","degreeconductor96","evenconductor96","axisinverse96","axisinduction96","noverticalline96","ordinarylines96","mergedpairs96","strictpairs96","fieldproduct96","incidentorder96","testconductor96","paramcover96","orientedcontact96","orienteddegree96","pairpaths96","cosetreps96","generatedsubgroup96","nodeturn96","zeroholes96","actualzeros96","zeroscale96","twocharges96","twomarks96","threezerotable96","fourcycle96","terminalthree96","fixedbase96","arithmeticlimit96","exactdx96","ordinaryram96","highcharge96","componentcost96","rankordinary96","differentialmodel96"]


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
