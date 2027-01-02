"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["twoends99","fixbase99","fixedrectangle99","poletransport99","ramifiedroot99","residuezero99","conicnormal99","commoncharts99","tangent99","tangentlift99","tangentslope99","nofinitepole99","firstchange99","doubledegree99","excludedouble99","conicinverse99","involution99","conicfirst99","conicsecond99","endaxis99","onenode99","explicitfactor99","content99","twocovers99","exactprimitive99","polebranch99","zeroaxis99","checktwo99","embedding99","chebyshev99","equivalences99","planeconic99","conicshear99","reconstruct99","pointcount99","reversecubic99","reverselong99","cubicfibres99","ramifiedlines99","poleequiv99","ratioaudit99","ratioboundary99","literature99","higher99","twicevisible99","orient99","hermite99","areacorrection99","correction99","oddterm99","constant99","eliminated99","normpoly99","cone99","singlecheck99","reversehigher99","highfibre99","highrectangle99","ruled99","blowzero99","blowinfty99","normalization99","stardet99","starcoeff99","hyperplane99","primitiveclass99","smallpoles99","branchrigid99","autstar99","evenonly99","quotientcone99","evenmap99","evenrealize99","atlascheck99","branchcycles99","alternating99","rotations99","signlift99","blocklattice99","checkblocks99"]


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
