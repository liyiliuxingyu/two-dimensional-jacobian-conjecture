"""Convert the fixed research notes to LaTeX fragments for book.tex."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FILES = ["contracted58","ordermin58","lossatlimit58","purecase58","polyparameter58","euclideancancel58","lastfactor58","exceptionalpencil58","contractiontheorem58","positivecone58","threeterms58","distinctdegrees58","threeforms58","derivativeloss58","singleroot58","affineorder58","axialsplit58","equalcancel58","pencilreduction58","twobranchtargets58","nonnegativetheorem58","laurenttriangle58","bothaxes58","strictweights58","smallwedge58","dualcurve58","criticalimage58","envelopeorders58","dualexclusion58","tripleleading58","residualdegree58","orderbudget58","denomslopes58","uniqueminima58","finiteaxis58","sharedzero58","logratio58","oppositetie58","onepower58","oppositepure58","smallderivative58","tworoots58","coneoforders58","finalcost58","strictresult58","dualvaluation58","twocritical58","lowtie58","mutualpoles58","equalderivative58","lowpure58","lowmixed58","monicsecond58","topmixed58","solitaryroot58","sharedcontact58","twoindependent58","toploss58","steepbounds58","leadingtarget58","zeroorder58","twothree58","resonantcounts58","fullmultiplicity58","inward58","forcedlaurent58","oppositeends58","splitcolumn58","finiteangle58","lastresidue58","splitcost58","lastinteger58","threepure58","derivativeprofile58","onehighroot58","degreeledger58","costcombined58","lastthree58","oneremaining58","signedtheorem58","subfield58","supportsize58","bilinear58","unitderivative58","criticalfibres58","bothroots58","denominatorpoles58","rectangle58","correctedmoment58","nonzerocorrection58","terminaljoin58","nextcoefficient58","twoplaces58","twoendvalues58","localcone58","cusppair58","eulerbudget58","rankdefect58","blockindex58","fourmarks58","movesupport58","blockdeficit58","outerloops58","twoperiods58","orbitstar58","poweredaxes58","twokinds58","constantshifts58","oneshift58","shiftderivative58","bothshift58","twocentres58","twoorders58","secondpolepair58","axisloss58","differentialpair58","degreegap58","onecentre58","distinctcentres58","equaldegrees58","alllifts58","phasemismatch58","equalcentres58","fermatfibres58","rectangles58","normalbranch58","trueinertia58","torusconstant58","twopunctures58","tracedescent58","diagonalaction58","supportlattice58","exactcongruence58","factororbit58","fourterms58","inverserows58","onecriticalpole58","logarithmicregularity58","valuationline58","endmarked58","splitnegative58","fourresult58","flatdirect58","mincheck58","auditderivative58","auditscope58","boundaries58"]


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
    # Per-chapter display layout for the print edition.
    brk = {"lowtie58": (r"X=M_0/M_2", r"Y=M_1/M_2,\quad", r"\tag{3231}"),
           "equalderivative58": (r"d=\deg U", r"\tau=d-h>0,\quad", r"K=-\deg J ."),
           "inward58": ("M_0=Q^b", r"M_2=P^r Q^v,\qquad", r"x=rp+(v-b)q>0 .")}
    if name in brk:
        first, mid, last = brk[name]
        assert first in source and mid in source and last in source
        source=source.replace(first,r"\begin{gathered}"+first,1)
        source=source.replace(mid,mid.split("\\")[0]+r"\\",1) if name!="equalderivative58" else source.replace(mid,r"\tau=d-h>0,\\",1)
        stop = r"\end{gathered}"
        source=source.replace(last,stop+last if name=="lowtie58" else last+stop,1)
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
                yield inline(s)
    assert not display and not table


if __name__ == "__main__":
    for i, name in enumerate(FILES):
        (HERE / f"part{i}.tex").write_text("\n".join(render(name)), encoding="utf8", newline="\n")
