"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["kernel55","winding55","rings55","trace55","constants55","regular55","prefix55","forced55","bound55","zero55","orders55","leading55","explicit55","levels55","binomial55","infinity55","scalar55","constant55","linear55","first55","lower55","inverse55","pole55","higher55","paths55","cylinder55","rational55","images55","escape55","leaves55","criterion55","triple55","equality55","topology55","quotient55","involution55","primitive55","pairs55","lifting55","characters55","transport55","recovery55","large55","exceptional55","short55","four55","translations55","genera55","divisibility55","ordinary55","axis55","integral55","branches55","meet55","symmetric55","tower55","table55","motions55","degree55","reproduce55","tworoot55","bidegree55","chart55","self55","integralpair55","rotation55","meeting55","firstedge55","far55","zeroedge55","irreducible55","rootlift55","genus55","divisor55","intersections55","general55","open55","simultaneous55","discriminant55","split55","residue55","combined55","three55","others55","audit55","rationalmap55","obstruction55","triangle55","rising55","twogroups55","diagonal55","contacts55","largeblocks55","smallblocks55","leftovers55","paritytwo55","differences55","totalshift55","shiftorder55","blockcheck55","fromend55","compareweights55","nextedge55","degreebound55","jettheorem55","linearized55","extra55","automatic55","logterm55","actions55","invariants55","classification55","adjacent55","edgecondition55","realize55","equivariant55","descentjet55","uniquedata55","triangularjet55","poledata55","jetcheck55","commonseries55","minproduct55","persistence55","annulus55","coefficients55","support55","phases55","equalityrotate55","liftjet55","leadinglift55","binomiallift55","analytic55","criticalterm55","actualaxis55","contactroots55","allcounts55","targetpoint55","torus55","strictcount55","balancechart55","rotations55","countphase55","allends55","targetdisks55","boxbound55","outsideall55","allaxes55","regularpieces55","boundaryaction55","twoloops55","connectedfiber55","joining55","activedegree55","globalindex55","fixedroot55","avoidance55","gluingroot55","endrotation55","squaredegree55","toruscheck55","scope55"]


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
