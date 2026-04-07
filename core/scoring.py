"""
Security Scoring Module.
Calculates the overall security grade for the audited project based on the severity
of the discovered vulnerabilities.
"""


def calculate_score(audit_results: list):
    """
    Calculates the final security score and assigns a letter grade and badge color
    based on the aggregated audit results.

    Args:
        audit_results (list): A list of dictionaries containing the audited file paths
                              and their corresponding VulnerabilityReport objects.

    Returns:
        tuple: A tuple containing:
            - score (int): The final numerical score (0-100).
            - grade (str): The corresponding letter grade (A, B, C, D, or F).
            - color (str): The color code used for generating the shields.io markdown badge.
    """
    # Initialize the project with a perfect score of 100
    score = 100

    # Iterate through all the reports to apply penalty deductions
    for result in audit_results:
        rep = result['report']

        # If the file is secure, no penalties are applied; move to the next file
        if not rep.is_vulnerable:
            continue

        # Safely convert severity to lowercase for reliable string matching
        severity = rep.severity.lower()

        # Apply strict point deductions based on the severity of the vulnerability
        if "critical" in severity:
            score -= 25
        elif "high" in severity:
            score -= 15
        elif "medium" in severity:
            score -= 5
        elif "low" in severity:
            score -= 2

    # Ensure the final score does not drop below 0 (bounds checking)
    score = max(0, score)

    # Map the numerical score to a standard letter grade and a visual badge color
    if score >= 90:
        return score, "A", "brightgreen"
    elif score >= 75:
        return score, "B", "green"
    elif score >= 60:
        return score, "C", "yellow"
    elif score >= 40:
        return score, "D", "orange"
    else:
        return score, "F", "red"