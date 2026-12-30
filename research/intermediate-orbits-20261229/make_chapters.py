"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["outside63","endloops63","orbits63","rootmap63","factoroutside63","generalchart63","translations63","boundaryshift63","summation63","twomoved63","toricend63","endinertia63","localroots63","doublepoint63","adjacentweights63","fourweights63","notwonow63","checkpair63","smallthree63","threeinside63","coordinatefamily63","volumeunit63","onepuncture63","twopunctures63","slicebudget63","fiveratio63","singlefive63","lastgroup63","lastquotient63","regularmark63","largeend63","ramend63","ramself63","opensurface63","laterbranches63","margins63","actualtree63","samelocal63","mixedlast63","outgoingpole63","centerindex63","fiveexcluded63","smallformal63","singletriple63","triplesmooth63","rankzeromap63","tripleadjunction63","weilpair63","twoaverages63","tripleaverage63","rankoneoverlap63","zeroquotient63","extrapair63","triplebound63","notriples63","allcolors63","commonscale63","entireintersection63","nonimmersed63","singlemax63","smallsum63","fourheights63","fourtwist63","ninegone63","checksums63","affineruling63","sumdelta63","rationaltree63","spliteq63","splitode63","nextintegers63","terminaldirect63","justoneterminal63","missingfinite63","backmixed63","backpure63","sixsum63","seventeencut63","reversecheck63","continued63"]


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
                if ".lean" in s or ".py" in s or "Dubouloz" in s:
                    yield r"{\raggedright "+inline(s)+r"\par}"
                else:
                    yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
