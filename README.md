# Python & Go: The Complete Programming, Systems Engineering & Ethical Cybersecurity Masterclass

A side-by-side practical learning guide for Python and Go, spanning computer science foundations, systems engineering, networking, software development, cybersecurity, and 24 practical projects — compiled into 6 downloadable PDF volumes.

## About

**Title:** PYTHON & GO: THE COMPLETE PROGRAMMING, SYSTEMS ENGINEERING & ETHICAL CYBERSECURITY MASTERCLASS  
**Subtitle:** From Beginner to Advanced Professional — A Side-by-Side Practical Learning Guide  
**Edition:** 2026 Comprehensive Edition  
**Format:** Academic & Industry Reference (PDF)

## Repository Structure

```
textbook/
├── assets/
│   └── styles/
│       └── book.css              # WeasyPrint A4 paged-media stylesheet
├── build/
│   └── builder.py                # PDF compilation script
├── chapters/
│   ├── part1/                    # Part 1 — Foundations
│   ├── part2/                    # Part 2 — Python Programming
│   ├── part3/                    # Part 3 — Go Programming
│   ├── part4/                    # Part 4 — Side-by-Side Comparisons
│   ├── part5/                    # Part 5 — Operating Systems
│   ├── part6/                    # Part 6 — Networking
│   ├── part7/                    # Part 7 — Development Categories
│   ├── part8/                    # Part 8 — Software Engineering
│   ├── part9/                    # Part 9 — Executables & Distribution
│   ├── part10/                   # Part 10 — Cybersecurity
│   └── appendices/
│       ├── chA_references.html   # Appendix A: References
│       ├── chB_glossary.html     # Appendix B: Glossary
│       └── chC_index.html        # Appendix C: Index & Command Reference
└── output/                       # Compiled PDF volumes
```

## Volumes

| Volume | Title | Contents |
|--------|-------|----------|
| 1 | Foundations & Python Programming | Parts 1–2 |
| 2 | Go Programming & Side-by-Side Comparisons | Parts 3–4 |
| 3 | Operating Systems & Networking | Parts 5–6 |
| 4 | Software Development & Engineering | Parts 7–8 |
| 5 | Executables, Distribution & Cybersecurity | Parts 9–10 |
| 6 | Appendices | References, Glossary, Index |

## Building the PDFs

```bash
# Clone the repo
git clone https://github.com/BlackRootSec/<repo-name>.git
cd <repo-name>/textbook

# Install dependencies
pip install weasyprint

# Build all 6 volumes
python3 build/builder.py

# Output lands in output/
ls output/
```

## Target Environments

- Windows 11 (PowerShell / Windows Terminal)
- WSL2 Kali Linux (Bash)
- VS Code, Git/GitHub
- Python 3, Go
- XAMPP, MySQL/SQLite
- Burp Suite / OWASP ZAP (authorized testing only)

## ⚠️ Ethical Security Notice

All cybersecurity content in this textbook is for **authorized, educational, isolated-lab testing only**. Testing systems you do not own or have explicit written authorization to test is illegal and unethical. See Appendix C for the full Rules of Engagement and Responsible Disclosure checklist.

## License

[LICENSE](LICENSE)

---

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
