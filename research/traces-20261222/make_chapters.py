"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["entrance42","first42","terminal42","horizontal42","single42","split42","wronskian42","cover42","trees42","field42","firsttrace42","unified42","original42","primitive42","remainder42","certificate42","reduced42","exclusion42","sixroot42","birational42","trivalent42","expansion42","sixclasses42","affine42","columns42","minor42","earlier42","oneorbit42","roots42","many42","slopes42","lower42","centering42","invariant42","radius42","cross42","interpolation42","residual42","contradiction42","double42","four42","parabola42","degree2442","constant42","linear42","both42","low42","high42","count42","twovalues42","degree1642","conjugates42","newtrace42","eliminate42","span42","audit42","oddbounds42","sixcenters42","sixorders42","sevenpair42","oddslope42","oddchart42","integral42","polyintegral42","bothfourteen42","equality42","eleven42","firstjet42","toptrace42","fortysplit42","highdiscs42","outside42","lastlinear42","sixteen42","ygap42","gapend42","twohigh42","nineorders42","ahead42","generator42","seventy42","different42","logic42","replayguide42","next42"]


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
