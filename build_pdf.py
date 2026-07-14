"""
Build a clean, compact PDF-ready markdown from the Python Handbook.
- Skips README.md and START_HERE.md (repo navigation, not book content)
- Adds a clean cover page + compact TOC
- Strips version/stats lines
- Adds About the Author at the end
"""
import os
import re
import glob

# ── Cover Page ──────────────────────────────────────────────────
COVER = r"""
<div style="display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; height:100vh; padding:40px 30px; box-sizing:border-box;">
<h1 style="font-size:44px; font-weight:900; color:#1e40af; border:none; page-break-before:auto; margin:0; letter-spacing:-0.5px; line-height:1.1;">The Python Mechanics Handbook</h1>
<p style="font-size:20px; font-weight:600; color:#334155; margin-top:28px; line-height:1.4;">A Deep-Dive into Memory, Internals, and Architecture</p>
<p style="font-size:14px; color:#64748b; margin-top:16px; font-style:italic; line-height:1.5;">From programming basics to production-ready Python<br/>with data engineering depth.</p>
<div style="margin-top:36px; padding:12px 36px; border:2px solid #3b82f6; border-radius:8px; background:#eff6ff;">
<p style="font-size:12px; font-weight:600; color:#1e40af; margin:0; letter-spacing:0.5px;">26 Chapters · Python 3.12+ · Internals-First Approach</p>
</div>
</div>

## Table of Contents

| # | Chapter |
|---|--------|
| 0 | Before Python — Your Learning Environment |
| 1 | Introduction to Python |
| 2 | How Python Works Internally |
| 3 | Variables, Objects, and References |
| 4 | Python Data Types |
| 5 | Operators |
| 6 | Strings Deep Dive |
| 7 | Collections and Data Structures |
| 8 | Control Flow |
| 9 | Loops and Iteration |
| 10 | Functions |
| 11 | Comprehensions |
| 12 | Iterables, Iterators, and Generators |
| 13 | Exception Handling |
| 14 | File Handling |
| 15 | Modules and Packages |
| 16 | Object-Oriented Programming |
| 17 | Functional Python |
| 18 | Python Memory and Performance |
| 19 | Advanced Python |
| 20 | Data Engineering Python |
| 21 | Python Before Pandas |
| 22 | Python Before Airflow |
| 23 | Python Before Spark |
| 24 | Common Python Mistakes |
| 25 | Final Master Revision |
| 26 | Python Practical Toolkit & Collection Mastery |
| — | Practice Solutions |

<div style="page-break-after:always;"></div>

"""

# ── About the Author ───────────────────────────────────────────
ABOUT_AUTHOR = """

<div style="page-break-before:always; text-align:center; padding-top:80px;">
<h1 style="font-size:28px; color:#1e40af; border-bottom:2.5px solid #3b82f6; display:inline-block; padding-bottom:6px; page-break-before:auto;">About the Author</h1>
<div style="max-width:400px; margin:36px auto; padding:32px 40px; border:1px solid #e2e8f0; border-radius:12px; background:#f8fafc; text-align:center;">
<p style="font-size:12px; color:#64748b; margin-bottom:4px;">Created by</p>
<h2 style="font-size:26px; color:#0f172a; border:none; margin:8px 0 12px 0;">Srujan Prabhu</h2>
<p style="font-size:13px; font-weight:600; color:#334155;">B.Tech Computer Science (Data Science)</p>
<p style="font-size:12px; color:#475569; margin-top:16px; margin-bottom:4px;">Currently focusing on</p>
<p style="font-size:13px; font-weight:600; color:#1e3a5f; line-height:1.8;">Java Backend Engineering<br/>Data Structures & Algorithms<br/>Spring Boot<br/>Backend System Design</p>
<hr style="border:none; border-top:1px solid #e2e8f0; margin:20px 0;"/>
<p style="font-size:11px; color:#2563eb;"><a href="https://www.linkedin.com/in/srujan-prabhu-itukulapati-104511324" style="color:#2563eb;">linkedin.com/in/srujan-prabhu-itukulapati-104511324</a></p>
</div>
<p style="font-size:12px; color:#94a3b8; font-style:italic; margin-top:30px;">Built for the learner who wants to understand Python — not memorize syntax.</p>
</div>
"""

# ── Lines / patterns to strip ──────────────────────────────────
STRIP_PATTERNS = [
    re.compile(r'^\*Handbook version.*$', re.MULTILINE),
    re.compile(r'^\*\*Version:\*\*.*$', re.MULTILINE),
    re.compile(r'^.*26 parts \(0–25\).*$', re.MULTILINE),
    re.compile(r'^.*~12,000 lines.*$', re.MULTILINE),
    re.compile(r'^\*Next:.*$', re.MULTILINE),
    re.compile(r'^\*Previous:.*$', re.MULTILINE),
    re.compile(r'^\*Built for the learner.*$', re.MULTILINE),
    # Remove markdown links like [Part 7](part_07...) but keep the text
    re.compile(r'\[([^\]]+)\]\(part_\d+[^\)]*\)', re.MULTILINE),
    re.compile(r'\[([^\]]+)\]\(START_HERE\.md\)', re.MULTILINE),
    re.compile(r'\[([^\]]+)\]\(README\.md\)', re.MULTILINE),
    re.compile(r'\[([^\]]+)\]\(PRACTICE_SOLUTIONS\.md\)', re.MULTILINE),
    re.compile(r'\[([^\]]+)\]\(nexusmart\.py\)', re.MULTILINE),
    re.compile(r'\[([^\]]+)\]\(diagrams/\)', re.MULTILINE),
]

# Patterns where we replace with group 1 (keep link text, remove link)
LINK_PATTERNS = [
    re.compile(r'\[([^\]]+)\]\(part_\d+[^\)]*\)'),
    re.compile(r'\[([^\]]+)\]\(START_HERE\.md\)'),
    re.compile(r'\[([^\]]+)\]\(README\.md\)'),
    re.compile(r'\[([^\]]+)\]\(PRACTICE_SOLUTIONS\.md\)'),
    re.compile(r'\[([^\]]+)\]\(nexusmart\.py\)'),
    re.compile(r'\[([^\]]+)\]\(diagrams/?\)'),
]

# Lines to completely remove
REMOVE_LINES = [
    'Your **single path from zero programming knowledge**',
    '### Ready to study?',
    '**Not the primary goal of this volume:**',
]

def clean_content(text):
    """Clean a chapter's content for PDF."""
    # Replace internal links with just the text
    for pat in LINK_PATTERNS:
        text = pat.sub(r'\1', text)
    
    # Remove version/stats lines
    for pat in STRIP_PATTERNS:
        text = pat.sub('', text)
    
    # Remove specific lines
    lines = text.split('\n')
    cleaned = []
    for line in lines:
        skip = False
        for remove in REMOVE_LINES:
            if remove in line:
                skip = True
                break
        if not skip:
            cleaned.append(line)
    
    text = '\n'.join(cleaned)
    
    # Collapse 3+ consecutive blank lines into 2
    text = re.sub(r'\n{4,}', '\n\n\n', text)
    
    return text

def main():
    # Chapter files in order (skip README.md and START_HERE.md)
    files = []
    for i in range(0, 27):
        pattern = f"part_{i:02d}_*.md"
        matches = sorted(glob.glob(pattern))
        if matches:
            files.extend(matches)
    
    files.append("PRACTICE_SOLUTIONS.md")
    
    combined = [COVER]
    
    for file in files:
        if not os.path.exists(file):
            print(f"  Skipping (not found): {file}")
            continue
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        content = clean_content(content)
        if not content.endswith('\n'):
            content += '\n'
        combined.append(content)
        print(f"  Added: {file}")
    
    # Add About the Author
    combined.append(ABOUT_AUTHOR)
    
    final = "\n\n".join(combined)
    
    with open("full_python_handbook.md", "w", encoding="utf-8") as f:
        f.write(final)
    
    print(f"\nCreated full_python_handbook.md ({len(combined)} sections)")

if __name__ == "__main__":
    main()
