"""
Main Entry Point.
Orchestrates the entire Autonomous AI Security Auditor workflow, including user input handling,
secure directory traversal, AI analysis, database logging, and report generation.
"""

import os
from datetime import datetime
from pathlib import Path
from core.auditor import audit_code
from core.database import save_audit_result
from core.reporter import generate_markdown_report, generate_summary_report
from core.scoring import calculate_score


def get_all_files(directory_path):
    """
    Recursively scans a directory for supported source code files while
    ignoring standard configuration and environment directories.

    Args:
        directory_path (str): The root path to begin the search.

    Returns:
        list: A list of absolute file paths targeted for the security audit.
    """
    # Define the file extensions supported by the AI auditor
    extensions = {'.py', '.js', '.php', '.go', '.java', '.ts'}
    files_to_scan = []

    # Define directories that should be skipped to save time and API tokens
    ignored_dirs = {'.git', '.venv', 'venv', '__pycache__', 'node_modules', 'reports', '.github'}

    for root, dirs, files in os.walk(directory_path):
        # Modify the 'dirs' list in-place to prevent os.walk from entering ignored directories
        dirs[:] = [d for d in dirs if d not in ignored_dirs]

        for file in files:
            if Path(file).suffix in extensions:
                files_to_scan.append(os.path.join(root, file))

    return files_to_scan


def main():
    """
    The main execution workflow for the CLI application.
    Handles secure input validation, batch processing, and global result aggregation.
    """
    print("=" * 60)
    print("🕵️‍♂️  AUTONOMOUS AI SECURITY AUDITOR (BULK SCAN)  🕵️‍♂️")
    print("=" * 60)

    # Prompt the user for the target file or directory
    path_input = input("\nEnter path to file or directory: ").strip()

    # DEFENSIVE PROGRAMMING: Secure Path Resolution
    # Using strict=True ensures the path actually exists and prevents Path Traversal vulnerabilities
    try:
        target_path = Path(path_input).resolve(strict=True)
    except FileNotFoundError:
        print(f"❌ Error: Path '{path_input}' does not exist!")
        return
    except Exception as e:
        print(f"❌ Invalid input: {e}")
        return

    # Determine if the user provided a single file or a directory
    if target_path.is_file():
        files_to_scan = [str(target_path)]
    else:
        print(f"📁 Scanning directory: {target_path}")
        files_to_scan = get_all_files(str(target_path))

    # Exit early if no scannable files were found
    if not files_to_scan:
        print("⚠️ No supported source files found.")
        return

    print(f"🔍 Found {len(files_to_scan)} files. Starting AI Audit...")

    # --- SESSION SETUP ---
    # Create a unique, timestamped directory for the current scanning session
    # to keep reports organized and prevent overwriting previous results.
    session_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_name = target_path.name if target_path.name else "project"

    # Example: reports/scan_AI-Security-Auditor_20260407_121500
    session_dir = Path("reports") / f"scan_{target_name}_{session_timestamp}"
    session_dir.mkdir(parents=True, exist_ok=True)

    all_results = []

    # Process each discovered file one by one
    for i, file_path in enumerate(files_to_scan, 1):
        print(f"[{i}/{len(files_to_scan)}] Analyzing: {file_path}")

        try:
            # Read the source code from the file
            with open(file_path, "r", encoding="utf-8") as f:
                code_content = f.read()

            # Execute the AI security audit
            report = audit_code(code_content, file_path)
            all_results.append({'file': file_path, 'report': report})

            # Log the findings into the SQLite database
            save_audit_result(file_path, report)

            # Generate the detailed markdown report and save it to the session directory
            generate_markdown_report(report, file_path, session_dir)

            # Output real-time feedback to the console
            status = "🚨 VULNERABLE" if report.is_vulnerable else "✅ SECURE"
            severity = f"| Severity: {report.severity}" if report.is_vulnerable else ""
            print(f"{status} {severity}")

        except Exception as e:
            # Catch and log any errors during file analysis to prevent the entire batch from crashing
            print(f"❌ Error analyzing {file_path}: {e}")

    # --- FINALIZATION ---
    # If at least one file was successfully scanned, generate the global summary
    if all_results:
        # Calculate the overall project grade
        score, grade, color = calculate_score(all_results)

        # Generate the master summary report
        summary_path = generate_summary_report(all_results, session_dir)

        print("\n" + "=" * 60)
        print(f"✅ BULK SCAN COMPLETE")
        print(f"🏆 FINAL GRADE: {grade} ({score}/100)")
        print(f"📂 Reports saved in: {session_dir}")
        print(f"📄 Summary: {summary_path}")
        print("=" * 60)


# Standard Python boilerplate to run the main function
if __name__ == "__main__":
    main()