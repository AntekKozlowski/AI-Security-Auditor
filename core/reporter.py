"""
Report Generation Module.
Responsible for dynamically creating beautifully formatted, Markdown-based
security audit reports for individual files and global project summaries.
"""

import os
from datetime import datetime
from pathlib import Path
from core.scoring import calculate_score


def generate_markdown_report(report, file_path: str, session_dir: Path) -> str:
    """
    Generates a detailed, professional security audit report for a single analyzed file.

    Args:
        report (VulnerabilityReport): The parsed AI audit results.
        file_path (str): The original path of the scanned source file.
        session_dir (Path): The dedicated directory for the current scan session.

    Returns:
        str: The absolute path to the newly generated Markdown report file.
    """
    # Ensure the target directory for the current scanning session exists
    session_dir.mkdir(parents=True, exist_ok=True)

    # Extract just the file name (e.g., 'main.py' from 'C:/project/main.py')
    file_name = Path(file_path).name

    # STRICT ALLOWLIST SANITIZATION:
    # We only permit alphanumeric characters, dots, underscores, and dashes.
    # This securely prevents Path Traversal attacks and invalid file name errors.
    safe_name = ''.join(c for c in file_name if c.isalnum() or c in ('.', '_', '-'))

    # Append microseconds (%f) to the timestamp to prevent file overwrite collisions
    # in case multiple files are processed within the exact same second.
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report_file = session_dir / f"audit_{safe_name}_{timestamp}.md"

    # Determine the visual badge based on the vulnerability status
    status_badge = "🚨 **VULNERABLE**" if report.is_vulnerable else "✅ **SECURE**"

    # Build the Markdown content using a list of strings.
    # This approach is safer and cleaner than massive multiline f-strings,
    # preventing formatting corruption when copying/rendering triple backticks.
    lines = [
        "# 🛡️ AI Security Audit Report",
        f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"**Target File:** `{file_path}`",
        f"**Overall Status:** {status_badge}",
        "---",
        "## 📊 Summary",
        f"* **Vulnerability Type:** {report.vulnerability_type}",
        f"* **Severity:** {report.severity}",
        "## 📝 Analysis",
        str(report.explanation),
        "## 💥 Exploit Scenario",
        "```text",
        str(report.exploit_example),
        "```",
        "## 🛠️ Remediated Code",
        "```python",
        str(report.remediated_code),
        "```"
    ]

    # Join the lines with newline characters to form the final document
    md_content = "\n".join(lines)

    # Write the content to the Markdown file
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(md_content)

    return str(report_file)


def generate_summary_report(audit_results: list, session_dir: Path) -> str:
    """
    Generates a global summary report containing the overall security grade,
    score, and a quick-reference table of all audited files.

    Args:
        audit_results (list): A list of dictionaries containing file paths and their reports.
        session_dir (Path): The dedicated directory for the current scan session.

    Returns:
        str: The absolute path to the generated summary Markdown file.
    """
    # Ensure the target directory exists
    session_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    summary_file = session_dir / f"SUMMARY_AUDIT_{timestamp}.md"

    # Calculate the final project score and obtain the corresponding grade/color
    score, grade, color = calculate_score(audit_results)
    vulnerable_count = len([r for r in audit_results if r['report'].is_vulnerable])

    # Construct the header and statistics section of the summary report
    lines = [
        "# 📊 Global Security Audit Summary",
        f"## 🏆 Project Security Grade: **{grade}** ({score}/100)",
        f"![Grade](https://img.shields.io/badge/Security_Grade-{grade}-{color}?style=for-the-badge)",
        f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"**Files Scanned:** {len(audit_results)}",
        f"**Vulnerable Files:** {vulnerable_count}",
        "---",
        "## 🛡️ Risk Overview",
        "| File Path | Status | Vulnerability Type | Severity |",
        "|-----------|--------|-------------------|----------|"
    ]

    # Dynamically populate the Markdown table with the results of each scanned file
    for result in audit_results:
        f_path = result['file']
        rep = result['report']

        status = "🔴 VULNERABLE" if rep.is_vulnerable else "🟢 SECURE"
        v_type = rep.vulnerability_type if rep.is_vulnerable else "N/A"
        severity = rep.severity if rep.is_vulnerable else "N/A"

        # Append a new row to the Markdown table
        lines.append(f"| `{f_path}` | {status} | {v_type} | {severity} |")

    # Add a footer note
    lines.append("\n\n--- \n*Detailed reports for each file can be found in this directory.*")

    # Combine all elements into the final Markdown string
    md_content = "\n".join(lines)

    # Write the summary to the disk
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write(md_content)

    return str(summary_file)