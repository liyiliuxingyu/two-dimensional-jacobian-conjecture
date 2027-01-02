"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["localunit108","remainderaudit108","intersectionaudit108","diskheight108","externalslope108","rationaldegree108","rotationdiv108","firstpole108","directiongain108","crosscheck108","polepath108","threedivision108","nonzeroray108","fourcases108","fourend108","terminalfive108","localfour108","largergcd108","ratioequal108","recurrenceaudit108","verticalmodel108","firstvariable108","uniformizer108","outergcd108","firstgenus108","branchforest108","affineattach108","evenroot108","divisibilityexit108","discretegain108","doublehigh108","pairtrial108","sixedge108","onefive108","twomean108","twoaffine108","twoderivative108","highthree108","firstaudit108","arithmeticcheck108","allsplits108","signedsegments108","leafcharge108","localresidues108","arithmeticgenus108","residuecount108","sumdrops108","subtreedivisors108","gcdcost108","descendingpath108","positivesign108","unramifiedchild108","zerochain108","gcdone108","justline108","modulusthree108","commonprefix108","perorbit108","lowthree108","splitverification108","manycenters108","meanpowers108","squarecube108","lowpoles108","globalsection108","allresidues108","highratio108","strictidentity108","inversemean108","exactforms108","primitivedegree108","simultaneousgaps108","fullrows108","gapcertificate108","quarticgaps108","quarticdet108","reflectedmoments108","shortparity108","centeredjets108","momentchecks108"]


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
