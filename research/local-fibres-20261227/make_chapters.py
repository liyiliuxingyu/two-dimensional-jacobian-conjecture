"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["twoslices56","positions56","localbound56","localroot56","tangent56","localeuler56","projection56","gap56","recover56","core56","decomposition56","finevalues56","circlelabels56","lowcenter56","lowcover56","signedcount56","capping56","capscheck56","compatible56","axiscosets56","annulus56","integral56","movingcircle56","cutindex56","disjointcaps56","collars56","limitcurve56","limitgenus56","limitattach56","indexmap56","limitfunction56","punctures56","wallcount56","rationalmap56","lower56","upper56","loss56","equality56","lastnode56","nodeode56","lexicographic56","nodeclusters56","nodeinteger56","localcut56","lastindex56","threeways56","formalprimitive56","oneorbit56","coefficients56","intermediate56","derivativecover56","equalgroups56","strictsupport56","twovalues56","cyclicstep56","onepole56","twopoles56","transpositionlift56","standardpair56","fourlift56","sixlift56","treeaction56","treekernel56","treetheorem56","invertedlift56","quaternion56","functionpower56","congruences56","endpointgcd56","torsion56","torsionfamily56","normalorbits56","cyclicquotient56","signsample56","lowside56","criticaltarget56","limitpaths56","residualphase56","copies56","jointaction56","actualpaths56","powerchecks56","sectors56","cuts56","assignment56","sectorindices56","transport56","preparation56","sectorparts56","sectoreuler56","sectorgraph56","negative56","negativecover56","negativelimits56","positive56","rigidity56","sectorcut56","sectorexterior56","sectorindex56","bottomcritical56","residualsites56","residualbound56","negprefix56","shifts56","tails56","divisibility56","sectorchecks56","formalsectors56","incoming56","recursion56","ending56","successors56","positiveloss56","stopnegative56","commonlist56","connecting56","interval56","farcuts56","nodecurve56","fillzero56","compactlift56","carry56","nodederivative56","nodeorders56","nodeparameters56","zeroless56","nodepieces56","containment56","componentindices56","statebudget56","stategraph56","statecut56","stateequivalence56","depthbound56","totals56","singlebranch56","chain56","superelliptic56","childgroup56","incominggcd56","nodechecks56","signedode56","necessary56","reconstruction56","sufficiency56","gcdfamily56","middlepowers56","extraroot56","extrapunctures56","unboundedratio56","denominatornegative56","denominatorpair56","lastnumerator56","signedchecks56","primebase56","originalslope56","basepositive56","basenegative56","basenumbers56","baseglobal56","patheproducts56","smallwidth56","fourbase56","fouraxis56","tripletypes56","twomasses56","mixedslopes56","slopetable56","smallverify56","parentbudget56","sixone56","sixwidth56","sixprofiles56","sixother56","twostepaudit56"]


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
    # Keep long displays inside the text block in G2964, G2976 and G3012.
    splits = {
        "torsionfamily56": (0, "\\quad\n       W=", "W="),
        "sectors56": (0, "\\qquad\n \\Phi_0=", r"\Phi_0="),
        "nodecurve56": (3, "\\quad\n   \\Phi=", r"\Phi="),
    }
    if name in splits:
        index, mark, keep = splits[name]
        parts = source.split("$$")
        i = 2*index+1
        left, sep, right = parts[i].partition(mark)
        assert sep
        parts[i] = ("\n" + r"\begin{gathered}" + "\n" + left.strip() + r"\\" +
                    "\n" + keep + right.strip() + "\n" + r"\end{gathered}" + "\n")
        source = "$$".join(parts)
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
            title_tex = inline(title)
            if "$" in title:
                assert "$s$" in title
                title_tex = r"\texorpdfstring{"+title_tex+"}{"+inline(title.replace("$s$", "s"))+"}"
            yield r"\chapter{"+title_tex+"}"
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
