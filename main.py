"""One Line on Next Week: Bitcoin and AI Agents: one-line entry for make.fun.

The program writes exactly one line - One bold line on next week: Bitcoin back above $55,000 by Friday, while an AI agent panic-sells the bottom, threads its feelings, and buys back higher — unsupervised. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 196 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'By Friday Bitcoin will be back above $55,000 — and at least one AI agent will have panic-sold the bottom, posted a thread about its feelings, and bought back higher, all without human supervision.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
