
import re

# Patterns that may indicate suspicious opportunity messages.
SUSPICIOUS_PATTERNS = {
    "urgency": [
        r"apply immediately",
        r"limited time",
        r"act now",
        r"urgent",
        r"last chance",
    ],
    "unrealistic_promises": [
        r"guaranteed acceptance",
        r"guaranteed scholarship",
        r"no qualifications required",
        r"instant approval",
    ],
    "payment_requests": [
        r"pay.*registration fee",
        r"send.*payment",
        r"processing fee",
        r"transfer.*money",
    ],
    "sensitive_information": [
        r"send.*password",
        r"share.*bank details",
        r"provide.*credit card",
        r"send.*id number",
    ],
}


def analyze_text(text):
    """
    Detect suspicious language indicators in an opportunity message.

    Returns findings with the matched evidence.
    This function does not determine whether an opportunity is fraudulent.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    findings = []

    for category, patterns in SUSPICIOUS_PATTERNS.items():
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                findings.append({
                    "category": category,
                    "pattern": pattern,
                    "evidence": match.group()
                })

    return findings
