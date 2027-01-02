"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["nonabelian62","meridians62","actualsheet62","firstvariable62","rawcover62","livetransport62","normalreach62","walkformal62","constantfront62","pencilrestriction62","polyclosed62","saturation62","secondroute62","divisorroot62","matchgerm62","cycliccheck62","primitivepencil62","basecircle62","limitproduct62","orbiteffect62","orbitshape62","threebranch62","triangleineq62","fortyone62","triangleformal62","primitivechoice62","euclidean62","spherical62","cosets62","smallprofiles62","shortmass62","coincidence62","threeimages62","directionformal62","highestgcd62","powerfactor62","diskgenus62","gcdslice62","pointstabilizer62","thirdroot62","tworemaining62","genustest62","fiveleft62","affinenormal62","eulertransfer62","virtualcircle62","smoothcover62","simpleaxis62","lastheight62","lastestimate62","twomodels62","contactagain62","threerows62","resolvent62","reflectlocal62","squareone62","vanishing62","invariantline62","sphericalend62","noenumeration62","fivechart62","sixchart62","affinearithmetic62","rationaldescent62","equivalences62","smallmeridian62","smallquotient62","regularsymmetry62","constantmatrix62","noprojective62","tworatios62","riccati62","tangent62","ranktest62","kerneltests62","rankidentity62","movingsupport62","coordinate62","conjugatepairs62","limitations62"]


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
