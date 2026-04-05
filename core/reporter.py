import os
from datetime import datetime


def generate_markdown_report(report, file_name: str) -> str:
    """
    Generates a professional security audit report in Markdown format.
    Creates a 'reports' directory if it doesn't exist.
    Returns the absolute or relative path to the generated file.
    """
    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = os.path.join(report_dir, f"audit_{file_name}_{timestamp}.md")

    status_badge = "🚨 **VULNERABLE**" if report.is_vulnerable else "✅ **SECURE**"

    md_content = f"""# 🛡️ AI Security Audit Report

**Date:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Target File:** `{file_name}`
**Overall Status:** {status_badge}

---

## 📊 Summary
* **Vulnerability Type:** {report.vulnerability_type}
* **Severity:** {report.severity}

## 📝 Analysis
{report.explanation}

## 💥 Exploit Scenario (Proof of Concept)
```text
{report.exploit_example}
```

## 🛠️ Remediated Code
Below is the secure version of the code suggested by the AI Auditor:

```python
{report.remediated_code}
```

---
*Generated automatically by Autonomous AI Security Auditor (SAST) pipeline.*
"""

    with open(report_file, "w", encoding="utf-8") as f:
        f.write(md_content)

    return report_file