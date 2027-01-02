"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["central100","regularcenter100","regularcount100","addedline100","closedline100","orderlemma100","ordinarycenter100","polecenter100","betaresidue100","centerrotation100","signedcenter100","axislift100","finerdescent100","shortedge100","localdegree100","transformed100","wholeaxis100","baseamount100","limits100","centerformal100","admissible100","necessary100","principal100","patchall100","choicecount100","alltop100","composeaux100","allcurves100","localproduct100","changestabilizer100","ramtable100","singularpoints100","eulerlift100","unramlist100","conserved100","anyplane100","hamcompare100","intrinsic100","ramimages100","selectable100","composelocal100","splitproof100","decompose100","middledefect100","leastcover100","divisordown100","middlepi100","passport100","badsemigroup100","conductor100","nobad100","twocolors100","eventual100","degreesample100","degreeformal100","etaleopen100","descentaffine100","intrinsicbase100","pairstandard100","gapbetween100","chainheight100","linearslope100","reciprocalpower100","forcedplane100","shortpull100","charttest100","converseaxis100","shorttop100","gapclassification100","shortequiv100","linearres100","varyingpower100","shearjet100","sheartranslation100","linearverify100","chooseany100","equalminimum100","nofields100","intrinsicproblem100","unfinished100"]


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
