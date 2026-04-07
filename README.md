# 🛡️ AI Security Auditor (Autonomous SAST System)

AI Security Auditor is an autonomous, high-performance **Static Application Security Testing (SAST)** system designed to act as a ruthless Senior Security Engineer. It features deep code analysis, OWASP Top 10 vulnerability mapping, automated Exploit Generation (PoC), and AI-driven secure code remediation.

The project demonstrates advanced DevSecOps integration, utilizing the **OpenAI API (GPT-4o)** for security reasoning, **Pydantic** for strict structured data validation, **SQLite** for persistent audit logging, and **Docker / GitHub Actions** for modern automated security pipelines.

## 📖 Project Description

The main goal of this app is to eliminate security flaws before they reach production. Instead of manual code reviews, you provide a source file or an entire directory (Python, JS, PHP, etc.), and the AI performs a deep architectural audit. It doesn't just find bugs—it explains the logic of the flaw, provides a **Proof of Concept (PoC)** payload that a hacker would use, and generates a fully rewritten, secure version of the code.

## ✨ Key Features

* **🧠 LLM-Powered Security Auditing**: Uses specialized security prompts to detect complex logic flaws, hardcoded secrets, and injection vulnerabilities that traditional regex-based scanners miss.
* **📂 Automated Bulk Scanning & Scoring**: Recursively scans entire directories, evaluates overall project risk, and assigns a final Security Grade (A to F) based on vulnerability severity.
* **🔒 Strict Structured Outputs**: Leverages **OpenAI's Structured Outputs** and **Pydantic** to guarantee that the AI always returns a valid, machine-readable security report without hallucinations.
* **💥 Exploit Scenario Generation**: For every detected flaw, the system generates a technical **Proof of Concept (PoC)** to demonstrate exactly how an attacker could compromise the application.
* **🛠️ Automated Code Remediation**: The Auditor doesn't just complain—it provides the complete, production-ready, secure version of the analyzed code.
* **📄 Session-Based Reporting**: Automatically generates detailed markdown reports and a global `SUMMARY_AUDIT.md` in dedicated, timestamped session folders, perfect for compliance documentation.
* **💾 Relational Data Persistence**: All audit records, severity levels, and vulnerability types are saved to a local **SQLite** database for historical tracking.
* **🐳 Global Docker Deployment**: Fully containerized environment that pulls the latest source code directly from GitHub, ensuring a consistent audit environment on any machine.
* **♾️ GitHub Actions CI/CD**: Every push to the repository triggers an automated security scan in the cloud, attaching the Markdown reports as downloadable job artifacts.

## 🏗️ Architecture & Project Structure

The project follows a clean, modular architecture, separating the AI "brain", reporting logic, and data persistence:

### 📂 Folder Structure

```text
AI-Security-Auditor/
├── .github/workflows/      # CI/CD: Automated SAST pipeline
│   └── sast.yml
├── core/                   # Logic & Utilities
│   ├── __init__.py
│   ├── auditor.py          # AI Engine: GPT-4o & Pydantic Schemas
│   ├── database.py         # DB Manager: SQLite Persistence
│   ├── reporter.py         # Report Engine: Markdown Generator
│   └── scoring.py          # Grading System: Risk evaluation & A-F score
├── test_files/             # Sample vulnerable/secure scripts for testing
├── reports/                # Auto-generated session folders (Git-ignored)
├── main.py                 # CLI entry point & orchestration
├── Dockerfile              # Docker image (builds directly from GitHub)
├── requirements.txt        # Python dependencies
├── .env.example            # Template for environment secrets
├── .gitignore              # Files excluded from version control
└── audit_logs.db           # Local SQLite database (Auto-generated)
```

## ⚙️ Configuration (.env)

Ensure a `.env` file is located in the root directory. Never commit this file to your public repository.
```text
OPENAI_API_KEY=YOUR_OPENAI_API_KEY
```

## 📥 Deployment & Usage

### Option A: Run via Docker (Recommended for Windows/Linux)

Build the image (this will pull the latest code from GitHub):
```cmd
docker build -t ai-security-auditor .
```

Run the container (passing your local .env and mapping the reports folder):
```powershell
docker run --env-file .env -v "${PWD}/reports:/app/reports" -it ai-security-auditor
```

### Option B: Run locally with Python (Windows)

Install dependencies:
```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run the application:
```cmd
python main.py
```
*When prompted, enter a file path or a directory (e.g., `.` to scan the entire project, or `test_files\`).*

## 🧪 Continuous Integration (CI/CD)

This project features a fully automated **GitHub Actions** pipeline.
1. Add your `OPENAI_API_KEY` to GitHub Repository Secrets.
2. Every **Push** or **Pull Request** triggers the `security_scan` job.
3. The runner performs an audit on the codebase and uploads the resulting **Markdown Reports** as downloadable artifacts, ensuring no vulnerability goes unnoticed.

## 👨‍💻 Author

Antoni Kozłowski, Cybersecurity Student