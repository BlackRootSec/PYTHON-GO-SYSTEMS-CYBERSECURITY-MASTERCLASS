#!/usr/bin/env python3
"""
textbook/build/builder.py
Automated compilation script for Python & Go Masterclass Textbook Volumes.
"""
import os
import sys
from weasyprint import HTML, CSS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLES_DIR = os.path.join(BASE_DIR, "assets", "styles")
CHAPTERS_DIR = os.path.join(BASE_DIR, "chapters")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")


def build_volume(volume_id, title, subtitle, chapters_list, output_filename):
    print(f"[*] Building Volume {volume_id}: {title} -> {output_filename}...")
    css_file = os.path.join(STYLES_DIR, "book.css")

    html_content = [
        "<!DOCTYPE html>",
        "<html lang='en'>",
        "<head>",
        "<meta charset='utf-8'>",
        f"<title>{title}</title>",
        f"<link rel='stylesheet' href='{css_file}'>",
        "</head>",
        "<body>",
        # Cover page
        "<div class='cover-page'>",
        "  <div>",
        "    <div class='cover-badge'>Enterprise Engineering & Cybersecurity Curriculum</div>",
        "    <div class='cover-title'>",
        "      <span class='highlight-py'>PYTHON</span> &amp; <span class='highlight-go'>GO</span><br>",
        "      SYSTEMS ENGINEERING &amp;<br>ETHICAL CYBERSECURITY",
        "    </div>",
        f"    <div class='cover-subtitle'>{subtitle}</div>",
        "  </div>",
        "  <div class='cover-meta'>",
        "    <div><strong>Edition:</strong> 2026 Comprehensive Edition</div>",
        "    <div><strong>Format:</strong> Academic &amp; Industry Reference</div>",
        "    <div><strong>Target Systems:</strong> Windows 11, WSL2 / Kali Linux, POSIX</div>",
        "  </div>",
        "</div>",
        # Table of contents
        "<div class='toc'>",
        "  <div class='toc-title'>Table of Contents</div>",
    ]

    current_part = None
    for ch_path, ch_title, ch_part in chapters_list:
        if ch_part and ch_part != current_part:
            current_part = ch_part
            html_content.append(f"  <div class='toc-part'>{ch_part}</div>")
        html_content.append(f"  <div class='toc-item'><span>{ch_title}</span></div>")

    html_content.append("</div>")

    # Append chapters content
    missing = []
    for ch_path, ch_title, ch_part in chapters_list:
        full_ch_path = os.path.join(CHAPTERS_DIR, ch_path)
        if os.path.exists(full_ch_path):
            with open(full_ch_path, 'r', encoding='utf-8') as f:
                ch_html = f.read()
            html_content.append(f"<div class='chapter-container'>{ch_html}</div>")
            html_content.append("<div class='chapter-separator'></div>")
        else:
            missing.append(full_ch_path)
            print(f"[!] Warning: Chapter file missing: {full_ch_path}")

    html_content.append("</body></html>")

    full_html = "\n".join(html_content)
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    print("[*] Rendering PDF with WeasyPrint...")
    html_obj = HTML(string=full_html, base_url=BASE_DIR)
    html_obj.write_pdf(output_path)
    print(f"[+] Successfully compiled: {output_path} ({os.path.getsize(output_path)} bytes)")
    if missing:
        print(f"[!] {len(missing)} chapter(s) were missing and skipped.")
    return output_path


VOLUMES = [
    {
        "id": 1,
        "title": "Volume 1 — Foundations & Python Programming",
        "subtitle": "Computer Science Foundations & Complete Python Programming Course",
        "chapters": [
            ("part1/ch01_computer_architecture.html", "Chapter 1: Computer Science & Systems Architecture Foundations", "Part 1 — Foundations"),
            ("part2/ch02_python_installation.html", "Chapter 2: Python Installation & Environment Setup", "Part 2 — Python Programming"),
            ("part2/ch08_python_data_types.html", "Chapter 8: Python Data Types & Structures", "Part 2 — Python Programming"),
            ("part2/ch09_python_oop_file_io.html", "Chapter 9: Python OOP & File I/O", "Part 2 — Python Programming"),
        ],
        "output": "Volume_1_Foundations_and_Python.pdf",
    },
    {
        "id": 2,
        "title": "Volume 2 — Go Programming & Side-by-Side Comparisons",
        "subtitle": "Complete Go Programming Course & Python vs Go Side-by-Side Masterclass",
        "chapters": [
            ("part3/ch03_go_installation.html", "Chapter 3: Go Installation & Environment Setup", "Part 3 — Go Programming"),
            ("part3/ch10_go_slices_maps_pointers.html", "Chapter 10: Go Slices, Maps & Pointers", "Part 3 — Go Programming"),
            ("part3/ch11_go_interfaces_generics.html", "Chapter 11: Go Interfaces & Generics", "Part 3 — Go Programming"),
            ("part4/ch04_variables_comparison.html", "Chapter 4: Variables & Types — Python vs Go", "Part 4 — Side-by-Side Comparisons"),
            ("part4/ch05_functions_comparison.html", "Chapter 5: Functions — Python vs Go", "Part 4 — Side-by-Side Comparisons"),
            ("part4/ch12_conditions_loops_comparison.html", "Chapter 12: Conditions & Loops — Python vs Go", "Part 4 — Side-by-Side Comparisons"),
            ("part4/ch13_collections_comparison.html", "Chapter 13: Collections — Python vs Go", "Part 4 — Side-by-Side Comparisons"),
            ("part4/ch14_file_json_http_comparison.html", "Chapter 14: File, JSON & HTTP — Python vs Go", "Part 4 — Side-by-Side Comparisons"),
        ],
        "output": "Volume_2_Go_and_Comparisons.pdf",
    },
    {
        "id": 3,
        "title": "Volume 3 — Operating Systems & Networking",
        "subtitle": "Operating Systems, System Programming & Internet Engineering",
        "chapters": [
            ("part5/ch15_process_management.html", "Chapter 15: Process Management", "Part 5 — Operating Systems"),
            ("part5/ch16_file_system_signals.html", "Chapter 16: File System & Signals", "Part 5 — Operating Systems"),
            ("part5/ch17_system_calls_sockets.html", "Chapter 17: System Calls & Sockets", "Part 5 — Operating Systems"),
            ("part6/ch06_concurrency_comparison.html", "Chapter 6: Concurrency Models — Python vs Go", "Part 6 — Networking"),
            ("part6/ch07_networking_comparison.html", "Chapter 7: Networking — Python vs Go", "Part 6 — Networking"),
        ],
        "output": "Volume_3_OS_and_Networking.pdf",
    },
    {
        "id": 4,
        "title": "Volume 4 — Software Development & Engineering",
        "subtitle": "Software Development Categories & Professional Software Engineering",
        "chapters": [
            ("part7/ch18_cli_tools.html", "Chapter 18: CLI Tools Development", "Part 7 — Development Categories"),
            ("part7/ch19_web_backend.html", "Chapter 19: Web Backend Development", "Part 7 — Development Categories"),
            ("part7/ch20_database_automation.html", "Chapter 20: Database & Automation", "Part 7 — Development Categories"),
            ("part8/ch21_testing.html", "Chapter 21: Testing & Quality Assurance", "Part 8 — Software Engineering"),
            ("part8/ch22_debugging_profiling.html", "Chapter 22: Debugging & Profiling", "Part 8 — Software Engineering"),
            ("part8/ch23_git_version_control.html", "Chapter 23: Git & Version Control", "Part 8 — Software Engineering"),
            ("part8/ch24_design_patterns.html", "Chapter 24: Design Patterns & Architecture", "Part 8 — Software Engineering"),
        ],
        "output": "Volume_4_Development_and_Engineering.pdf",
    },
    {
        "id": 5,
        "title": "Volume 5 — Executables, Distribution & Cybersecurity",
        "subtitle": "Executables & Software Distribution, and Cybersecurity & Secure Programming",
        "chapters": [
            ("part9/ch25_executable_formats.html", "Chapter 25: Executable Formats (PE & ELF)", "Part 9 — Executables & Distribution"),
            ("part9/ch26_python_packaging.html", "Chapter 26: Python Packaging & Distribution", "Part 9 — Executables & Distribution"),
            ("part9/ch27_go_modules.html", "Chapter 27: Go Modules & Cross-Compilation", "Part 9 — Executables & Distribution"),
            ("part10/ch28_secure_coding.html", "Chapter 28: Secure Coding Fundamentals", "Part 10 — Cybersecurity"),
            ("part10/ch29_cryptography.html", "Chapter 29: Cryptography & Secure Randomness", "Part 10 — Cybersecurity"),
            ("part10/ch30_web_security_testing.html", "Chapter 30: Web Security Testing (Authorized Labs Only)", "Part 10 — Cybersecurity"),
            ("part10/ch31_vulnerability_disclosure.html", "Chapter 31: Vulnerability Disclosure & Responsible Reporting", "Part 10 — Cybersecurity"),
        ],
        "output": "Volume_5_Distribution_and_Cybersecurity.pdf",
    },
    {
        "id": 6,
        "title": "Volume 6 — Appendices",
        "subtitle": "References, Glossary & Index",
        "chapters": [
            ("appendices/chA_references.html", "Appendix A: References & Further Reading", "Appendices"),
            ("appendices/chB_glossary.html", "Appendix B: Glossary", "Appendices"),
            ("appendices/chC_index.html", "Appendix C: Index & Command Quick Reference", "Appendices"),
        ],
        "output": "Volume_6_Appendices.pdf",
    },
]


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    built = []
    for vol in VOLUMES:
        try:
            path = build_volume(
                vol["id"],
                vol["title"],
                vol["subtitle"],
                vol["chapters"],
                vol["output"],
            )
            built.append(path)
        except Exception as e:
            print(f"[!] Failed to build Volume {vol['id']}: {e}")
    print(f"\n[+] Build complete. {len(built)} volume(s) compiled.")


if __name__ == "__main__":
    main()
