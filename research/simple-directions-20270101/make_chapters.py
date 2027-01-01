"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["signrecheck103","localresidue103","exposedsupport103","compatibility103","multiplicities103","firstlow103","lowrotation103","firstinfty103","cornercriterion103","reviewbasis103","multiplerays103","rowtest103","momentdisks103","newtonrecovery103","mixedcriterion103","tworows103","simpleradius103","secondchart103","secondremoved103","proofscope103","thirdchart103","highdivisibility103","noinnerface103","thirdparameters103","noninteger103","defect103","corrected103","correctedleading103","comparetop103","ratioarithmetic103","normalizedrows103","integerpowers103","negativebasis103","quadraticjet103","remaindereq103","incompatibility103","alternate103","fourthvertex103","fourthremoved103","firstpending103","resonant103","tiedremainder103","othervalues103","outsideend103","finiteexcluded103","singlesite103","outerdisks103","numberpoles103","lowergenus103","auxiliaryfiber103","projectpart103","highprojection103","zeroscale103","degreecontrol103","threecoeff103","polynomialfield103","commonfactor103","uppergenus103","firstgone103","warncases103","anyfield103","intermediateaverage103","leadingtrace103","anyaux103","averagedcoefficient103","genusnecessary103","floorheight103","combined103","conditionavailable103","uppercomparison103","verticalgroups103","verticalends103","splitcomparison103","edgeexception103","shortplus103","lostheight103","allsizes103","commonshift103","tracetrials103","winterconclusion103"]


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
