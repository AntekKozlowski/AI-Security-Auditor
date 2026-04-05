import os
import sys
from core.database import setup_database, log_audit
from core.auditor import audit_code
from core.reporter import generate_markdown_report

# Wymuszenie kodowania UTF-8 dla ładnych ikon w konsoli
sys.stdout.reconfigure(encoding='utf-8')


def read_file(file_path: str) -> str | None:
    """Helper function to read the source code file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"❌ Error: File '{file_path}' not found.")
        return None


def main():
    setup_database()

    print("=" * 60)
    print("🕵️‍♂️  AUTONOMOUS AI SECURITY AUDITOR (SAST)  🕵️‍♂️")
    print("=" * 60)

    file_path = input("\nEnter the path to the file you want to audit (e.g., test_files/bad_login.py): ")

    code_content = read_file(file_path)
    if not code_content:
        return

    file_name = os.path.basename(file_path)

    print(f"\n🔍 Analyzing '{file_name}' for vulnerabilities...")

    # 1. Wykonanie audytu przez AI
    report = audit_code(code_content, file_name)

    # 2. Zapis do bazy danych
    log_audit(
        file_name=file_name,
        is_vulnerable=report.is_vulnerable,
        vuln_type=report.vulnerability_type,
        severity=report.severity
    )

    # 3. Wyświetlenie wyników
    if report.is_vulnerable:
        print(f"\n🚨 [CRITICAL ALERT] VULNERABILITIES DETECTED IN {file_name.upper()} 🚨")
        print("-" * 60)
        print(f"📌 Type:     {report.vulnerability_type}")
        print(f"⚠️  Severity: {report.severity}")
        print(f"📝 Details:  {report.explanation}")

        # Generowanie raportu
        report_path = generate_markdown_report(report, file_name)
        print(f"\n📄 Detailed Markdown report generated: {report_path}")

        print("\n" + "=" * 60)
        print("🛠️  REMEDIATED SECURE CODE:")
        print("=" * 60)
        print(report.remediated_code)
    else:
        print(f"\n✅ [SECURE] No significant vulnerabilities found in {file_name}.")
        print(f"📝 Notes: {report.explanation}")

        # Nawet jeśli kod jest bezpieczny, możemy wygenerować raport
        report_path = generate_markdown_report(report, file_name)
        print(f"📄 Clean audit report generated: {report_path}")

    print("\n💾 Audit logged in database.")


if __name__ == "__main__":
    main()