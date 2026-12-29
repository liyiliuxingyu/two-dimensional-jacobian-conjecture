"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["allterminal61","innerpower61","primitive61","exceptionrange61","exceptions61","movingbase61","lifts61","liftpaths61","diskaction61","shiftorders61","packets61","model61","largesimple61","differences61","equalshift61","pure61","fiveandsix61","smallshifts61","array61","involution61","grow61","coarsest61","singlechart61","arraycheck61","redundant61","commonroot61","fullshift61","exteriorformula61","columncycles61","columnreturns61","globalwreath61","allfields61","chartaction61","stabilizer61","commoncheck61","pencil61","ramified61","semihomogeneous61","closure61","horizontal61","equalouter61","pairpencils61","integerlift61","crossdegree61","graph61","zerobranch61","signrays61","chartvaluation61","growaxis61","growother61","decay61","decaynegative61","decayderivative61","decaybound61","positiveb61","denominator61","twoestimates61","lastroot61","weightscheck61","zeroweight61","largepositive61","midpositive61","midpoles61","midbound61","lowpoles61","lowbound61","samecheck61","integercase61","oneroot61","threerays61","negativerow61","twoaxes61","integerpositive61","integerzero61","integermid61","equalend61","equalrays61","homderivative61","endwedge61","linearend61","linearprofile61","contactgain61","contactcases61","contactbalance61","contactlast61","contactformal61","edgecombined61","axisaudit61","pathaudit61","supportaudit61","twocolumns61","twospare61","twoclose61","fivechart61","twoverify61"]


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
