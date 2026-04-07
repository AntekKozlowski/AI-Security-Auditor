"""
AI Auditing Engine.
Handles secure communication with the OpenAI API and enforces structured responses
for Static Application Security Testing (SAST).
"""

import os
from openai import OpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables (e.g., OPENAI_API_KEY) from a local .env file
load_dotenv()

# Initialize the OpenAI client securely using the loaded environment variable
client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))


class VulnerabilityReport(BaseModel):
    """
    Pydantic model enforcing a strict JSON structure for the AI security report.
    This guarantees that the OpenAI API returns data in a predictable, strongly-typed format.
    """
    is_vulnerable: bool = Field(
        description="True if the code contains security vulnerabilities, False otherwise."
    )
    vulnerability_type: str = Field(
        description="The OWASP category or specific vulnerability name (e.g., SQL Injection, XSS). Return 'None' if secure."
    )
    severity: str = Field(
        description="Severity level: 'Low', 'Medium', 'High', 'Critical', or 'None'."
    )
    explanation: str = Field(
        description="Detailed explanation of the flaw, the root cause, and why it is dangerous."
    )
    exploit_example: str = Field(
        description="A brief Proof of Concept (PoC) payload or explanation of how an attacker could exploit this. 'N/A' if secure."
    )
    remediated_code: str = Field(
        description="The fully rewritten, secure version of the provided code snippet following secure coding guidelines."
    )


def audit_code(code_snippet: str, file_name: str) -> VulnerabilityReport:
    """
    Acts as the AI Application Security Engineer.
    Analyzes raw source code for vulnerabilities, explains them, and provides a secure rewrite.

    Args:
        code_snippet (str): The raw source code content to be analyzed.
        file_name (str): The name of the file being audited (provides context for the AI).

    Returns:
        VulnerabilityReport: A structured, parsed Pydantic object containing the audit results.
    """
    # Define the prompt combining the system's role, rules, and the target code
    prompt = f"""
    You are a Senior Application Security Engineer conducting a SAST (Static Application Security Testing) audit.
    Analyze the following code snippet from the file '{file_name}' for security vulnerabilities, strictly keeping the OWASP Top 10 in mind.

    Code to analyze:
    ```
    {code_snippet}
    ```

    Instructions:
    1. Determine if the code contains any security vulnerabilities.
    2. If vulnerable, clearly identify the vulnerability type and its severity.
    3. Explain the risk and root cause concisely.
    4. Provide an actionable exploit scenario (Proof of Concept) to demonstrate the impact.
    5. Write the fully remediated, production-ready, secure version of the code.
    6. If the code is perfectly secure, set is_vulnerable to False, explain why it's safe in the explanation field, and return the original code in the remediated_code field.
    """

    # Utilize the beta parse feature to enforce the structured JSON output
    # strictly based on the VulnerabilityReport Pydantic model.
    completion = client.beta.chat.completions.parse(
        model="gpt-4o-2024-08-06",
        messages=[
            {
                "role": "system",
                "content": "You are an elite cybersecurity auditor. Be precise, technical, and ruthless in finding flaws."
            },
            {"role": "user", "content": prompt}
        ],
        response_format=VulnerabilityReport,
    )

    # Return the safely parsed and validated Python object
    return completion.choices[0].message.parsed