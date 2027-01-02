"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["odelift76","valfield76","firstdisk76","shiftintegral76","evenodd76","degreeas76","twoshapes76","newtonfirst76","outerscale76","outeridentity76","toplinear76","stepsupport76","bottomrun76","supporttests76","dualchecks76","threeindices76","digitclaim76","evenconvolution76","oddconvolution76","lowratio76","tailfive76","tailpolys76","rootdisk76","shiftone76","binomial76","ratioaudit76","renewal76","strictconvex76","threesupport76","multijet76","uniquejets76","realroot76","closedinterval76","rectproof76","secondbin76","boundaryrow76","fourboundary76","fourdet76","ranktwo76","trigap76","formalscope76","allcoeff76","homoboundary76","fullrank76","goodprime76","expelv76","weightedrows76","auditweight76","matrixfirst76","matrixfollow76","matrixreverse76","secondranks76","gapsetup76","gaprec76","tworecurrences76","normalizegrid76","sumsgrid76","interpolate76","intervalstart76","stepbound76","intervalproof76","testdet76","formalextra76","smallsgap76","pureend76","twovars76","independentjets76","realray76","widths76","widthfive76","widththree76","realforce76","realfinish76","signsproof76","signcheck76","supportresult76","freshcheck76","lastadjacent76","adjacentmatrix76","nextadjacent76"]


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
