"""Generate the standalone Chinese XeLaTeX source from the ordered Markdown notes."""
import re
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
BASE = "JC-plane-contact-20261214"


def export_note(filename, label, chapter_ids):
    lines = (ROOT / filename).read_text(encoding="utf-8").splitlines()
    assert lines[0].startswith("# "), filename
    display_titles = {"delta": "四阶接近的非普通奇支", "appendix": "局部次数与尖支的排除"}
    if label in display_titles:
        lines[0] = "# " + display_titles[label]
    lines[0] += f" {{#{label}}}"
    source = "\n".join(lines)
    source = re.sub(r"^## (?:[一二三四五六七八九十]+[、　]|[1-9][.．] +|[1-9]　)", "## ", source, flags=re.M)

    if label in {"deltaray", "tworay", "fibercont"}:
        # This separate manuscript continues the preceding chapter as a section.
        source = re.sub(r"^(#{1,3}) ", r"#\1 ", source, flags=re.M)

    def local_link(match):
        title, target = match.groups()
        if target in chapter_ids:
            return f"[{title}](#{chapter_ids[target]})"
        return title

    source = re.sub(r"\[([^\[\]\n]+)\]\(([^()\s]+\.(?:py|md))\)", local_link, source)
    source = re.sub(r"(?<![`/])\b(verify_[a-zA-Z_0-9]+\.py)\b(?!`)", r"`\1`", source)
    # Give each section a book-wide unique destination in the PDF.
    number = 0
    processed = []
    for line in source.splitlines():
        if line.startswith(("## ", "### ")) and not re.search(r"\{#[^}]+\}$", line):
            number += 1
            line += f" {{#{label}-s{number}}}"
        processed.append(line)
    result = subprocess.run(["pandoc", "--from=markdown+tex_math_dollars+tex_math_single_backslash",
                             "--to=latex", "--top-level-division=chapter", "--wrap=none"],
                            input="\n".join(processed), text=True, capture_output=True, check=True)
    # Keep the short arithmetic tables and their headers together.
    latex = result.stdout
    latex = latex.replace(r"\begin{longtable}[]", r"\begin{center}\begin{tabular}")
    latex = latex.replace("\\endhead\n\\bottomrule\\noalign{}\n\\endlastfoot\n", "")
    latex = latex.replace(r"\end{longtable}", r"\bottomrule\end{tabular}\end{center}")
    if label == "appendix":
        latex = r"\begingroup\small\linespread{1.20}\selectfont" + "\n" + latex + "\n" + r"\par\endgroup"
    return latex


def main():
    ordered = [line.split() for line in (ROOT / "chapters.tsv").read_text(encoding="utf-8").splitlines() if line.strip()]
    chapter_ids = dict(ordered)
    preamble = (ROOT / "frontmatter.tex").read_text(encoding="utf-8")
    pieces = [preamble]
    for filename, label in ordered:
        if label == "appendix":
            pieces.append(r"\appendix")
        pieces.append(export_note(filename, label, chapter_ids))
    pieces.append(r"\end{document}")
    (ROOT / (BASE + ".tex")).write_text("\n".join(pieces), encoding="utf-8")


if __name__ == "__main__":
    main()
