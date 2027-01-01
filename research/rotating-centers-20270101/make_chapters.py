"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["recheck102","rotationsetup102","closedtarget102","eigenmate102","fixedline102","axisregular102","baseindependent102","eigenrectangle102","normalizedcenter102","simultaneousprice102","graphsection102","firstweight102","firstdegree102","outerweights102","poleprice102","highstrict102","globalorders102","limitaxis102","axisflat102","wholebounds102","faceverify102","limituniform102","branchnotsmooth102","primitiveorders102","contactresidual102","transversesum102","adjustbranch102","firstsupport102","widthbound102","deepestlift102","divisibilitydepth102","roottwists102","firstcase102","coprimebranch102","transverseone102","transverseonecheck102","contactformal102","tangentchecks102","globalmatching102","cruxmatching102","centralface102","centerbound102","orbitradius102","otherlines102","sumorbit102","innercount102","narrowcase102","forcededge102","regularcenter102","uniquepole102","inversechart102","disks102","powersum102","manycharts102","vandermonde102","leastexcluded102","boundarytrace102","directdivision102","ordinarydivision102","abstractobstruction102","widerange102","averagededge102","highonly102","prefixsize102","lowface102","negativewidth102","noroots102","onlyleaf102","rootchart102","twobound102","borderexample102","nextresidue102","faceintegers102","capacity102","nextfamilies102","outermost102","enlargedorbit102","dimensions102","exactinterval102","nextrotation102"]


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
