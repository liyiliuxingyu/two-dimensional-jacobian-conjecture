"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["setup85","endcheck85","toruscompare85","reduceddegrees85","finitehomology85","affineradius85","finiteouter85","gluedcenter85","firstperipheral85","cableroom85","nocabling85","armtest85","whichpair85","twodegree85","periodreview85","tripledepress85","twotraces85","fourcolumns85","fourmodel85","fivecolumns85","mainpivot85","smallfactor85","zeropivot85","fivemodel85","checktwopairs85","classification85","onecomplement85","abelianone85","pathsagain85","meridianclosure85","fiberclosure85","closurelimits85","commonprincipal85","chebinput85","squaredwronskian85","extrapoles85","twoscale85","legendre85","minimalcontacts85","heightpoly85","wronggrid85","oscillator85","halfwaves85","allnodes85","deepercoef85","paircontacts85","heightreview85","paircoordinates85","twopairs85","threepairs85","ultraweights85","thirdtrigonal85","fourlow85","fivelow85","uniqueeight85","coincidence85","thirdreview85","wholeboundary85","onepoint85","integercap85","lonelypair85","smallcatalog85","bigmandatory85","firstfraction85","nodeexponents85","negativesector85","forwardprefix85","sizedichotomy85","intersectionscale85","withoutbase85","cutoff85","staircase85","commonweights85","readlevels85","selflevels85","fromcurves85","levelcase85","prefixexample85","prefixreview85","nextdirection85"]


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
