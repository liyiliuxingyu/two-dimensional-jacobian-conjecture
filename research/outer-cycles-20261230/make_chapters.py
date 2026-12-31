"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["exactquestion81","characterjet81","axialblocks81","jetbasis81","weightdual81","topjet81","charlength81","epsorder81","jetsquare81","exactdisc81","globaldisc81","genuscost81","cuspfamily81","jetpivots81","jetweights81","ordinaryroots81","ordbasis81","rankprofile81","differentweights81","jetcheck81","tangentsetup81","localpair81","localdiag81","fiberpair81","logdiff81","crossheight81","selfheight81","unionheight81","heightchecks81","twosizes81","bothwronskians81","zeropair81","capbound81","oneimproved81","evencoincidences81","heightlimits81","outergoal81","innerreview81","nearagain81","powersagain81","rootreview81","productreview81","productsupport81","cosets81","independentp81","phaseprojection81","outererrors81","twocycles81","fourcycles81","eightnotation81","evennegative81","evenfirst81","oddsecond81","oddgap81","secondweight81","derivativephase81","oddprojection81","oddeliminate81","oneouter81","oddformal81","maskcheck81","phasejets81","quarticreduce81","centerlow81","quarticmatrix81","cellcertificate81","unshiftlinear81","unshiftrem81","shorttraces81","shortproduct81","tworows81","lastpair81","edgeunequal81","edgeequal81","negativealpha81","normsparse81","smallerperiod81","newthreshold81","shortverification81","nextreview81"]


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
