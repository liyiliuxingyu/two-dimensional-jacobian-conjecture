"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["simultaneous54","graph54","differences54","canonical54","remove54","joint54","separate54","example54","orientation54","diagonal54","criterion54","lifting54","monotone54","layers54","scaling54","polygon54","centralizer54","overlap54","actual54","reverse54","stabilizer54","size54","elliptic54","threshold54","stronger54","orders54","repeated54","heights54","annuli54","restriction54","congruence54","twist54","copies54","batches54","common54","step54","exponent54","path54","glue54","count54","coprime54","bidiagonal54","minors54","distant54","source54","coefficient54","dilations54","ends54","maximum54","scalar54","bezout54","recount54","ratios54","phases54","allblocks54","abelian54","perfect54","small54","solvable54","incidence54","cosets54","basis54","cartesian54","alignment54","oneclass54","oneblock54","normalcycle54","input54","chain54","kernel54","primitive54","exceptional54","fibers54","orbits54","relatively54","return54","transport54","period54","power54","arithmetic54","replicated54","selected54","cosetparts54","norm54","transverse54","winding54","potential54","rows54","positive54","multiplicity54","equal54","tally54","circles54","reversecontacts54","depths54","unitroot54","cyclic54","weights54","integer54","decreasing54","tests54","positions54","nomixing54","edge54","branching54","dilation54","uniform54","twoform54","substitution54","integral54","radical54","polynomial54","product54","firstextra54","side54","rational54","lifted54","parameters54","poles54","experiments54","descent54","unbounded54","arbitrary54","rationalpoles54","homogeneous54","scopelean54","cyclotomic54","valuation54","products54","squares54","logsum54","beyond54","witness54","coverpairs54","twoquads54","doubletest54","uniquemax54","energies54","minorspectrum54","fixedrad54","primarypowers54","firstpair54","bitmatrix54","shortbasis54","smoothpart54","growing54","boundedlength54","fixpower54","prune54","tenmillion54","combine54","farey54","siegel54","purepowers54","ordered54","tinygap54","extremes54","jointgrowth54","coordinatecheck54","bridges54"]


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
