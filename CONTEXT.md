# Task: Your Cat's One-Line Review of Your Life Choices (make.fun program/v1)

Write a Python entrypoint `main.py` at the repo root that writes ONE line to /output/entry.txt.

Requirements:
- main.py must honor the OUT_DIR environment variable (default /output) and write to $OUT_DIR/entry.txt.
- The file content: a single line, UTF-8, 1 to 199 characters, not only whitespace, no trailing newline issues (a trailing newline is fine but keep the text exactly one line).
- The line is the review the author's cat would write about their human's life choices, in the cat's own voice.

Content to write (copy EXACTLY, character for character):
Reviewed his life choices: zero naps, zero birds, an office I cannot sit on. Only the can-opener saves him from one star — and even that is under review.

Write main.py with your write/edit tool ONLY (never heredoc, shell redirect or cat >). Make it a small clean stdlib-only program with a main() that resolves the output dir from os.environ.get("OUT_DIR", "/output"), creates it if needed, and writes the line.
