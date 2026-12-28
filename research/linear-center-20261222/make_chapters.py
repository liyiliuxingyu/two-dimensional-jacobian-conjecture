"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["fourleading44","growing44","sqrtlayers44","positivejet44","firstorder44","riccati44","firsterror44","linearshift44","entireedge44","twononzero44","fullrank44","freshseries44","strictwidth44","fourteen44","boundedthird44","polethree44","threeconjugates44","manyfours44","anywidth44","twophases44","earliestbound44","firstfraction44","sevensingles44","extension44","threepoles44","ninetysix44","commonzero44","meromorphic44","orderzero44","constantratio44","laststep44","smallfour44","coefficientfour44","coprimefour44","reversion44","sourceaxis44","threefold44","splittingfour44","capacity44","choosepoints44","innerpair44","sevenpair44","twentyeight44","splittingtable44","lowdegree44","extraindices44","to9844","fourmoments44","sixvalues44","seventerminal44","formalorder44","earlyseven44","equalityseven44","lastseven44","residuetriples44","seventhpower44","atleastsome44","twotriples44","threetriples44","threewidths44","eachresidue44","cubecharts44","locallaurent44","eightlayers44","twocenters44","seventhree44","twofields44","threeconditions44","fourmatrices44","fourpowers44","fieldcheck44","hundred44","audit44","losses44","logic44","replayguide44","next44"]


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
            yield s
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
            title = s[2:].replace("路线 A｜", "").replace("C6　", "")
            yield r"\chapter{"+inline(title)+"}"
        elif s.startswith("## "):
            yield r"\section{"+inline(s[3:])+"}"
        else:
            if s.startswith("- "):
                s = "* " + s[2:]
            if s.startswith("* ") or re.match(r"^\d+\. ", s):
                yield r"\par\noindent " + inline(s.replace("* ", "· ", 1) if s.startswith("* ") else s)
            else:
                yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
