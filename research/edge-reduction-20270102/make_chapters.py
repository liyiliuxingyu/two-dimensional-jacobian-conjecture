"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["edgesubst112","bracketeq112","rightdegree112","twosigns112","localring112","domination112","valuation112","scaleunit112","topunit112","primitivegamma112","firstintegral112","residuepowers112","triplecollapse112","countpoles112","totaldegree112","rootunit112","sharperintegral112","scalecontact112","checkprime112","algebraicexit112","orderedfour112","orderfour112","gapfour112","detfour112","liftsix112","identitytable112","monomialorder112","makew112","hightrunc112","blockmultipliers112","finalrow112","cancelproof112","powerbound112","fieldsteps112","searchmethod112","rankchain112","pureinteger112","singlefour112","conditionalfour112","nextparts112","toprational112","twoerrors112","firstresidues112","secondresidues112","clearcolumn112","lowermoments112","liftedrow112","firstelim112","nextrow112","fourbyfour112","twobytwo112","reducednonzero112","squarecompat112","zerohead112","zeronext112","residualfree112","positivity112","obstructionroots112","checkjets112","conditionals112","compressed112","logweights112","globalpower112","clusterfree112","tangentmatrix112","finitepath112","exactlabels112","freescale112","zerolevel112","modulochoose112","injectionlift112","sameweights112","specialclasses112","halfpower112","fourgaps112","rankrows112","weightend112","comparecounts112","proofstatus112","nextscope112"]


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
                if ".lean" in s or ".py" in s or re.search(r"\$[^$]{15,}\$",s):
                    yield r"{\raggedright "+inline(s)+r"\par}"
                else:
                    yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
