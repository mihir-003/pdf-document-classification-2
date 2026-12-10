
import re


def extract_policy(text):

    patterns = {
        "policy_number": r"Policy\s*(?:No|Number)\s*[:#-]?\s*([A-Z0-9-]+)",
        "policy_holder": r"Policy\s*Holder\s*[:#-]?\s*(.+)",
        "premium": r"Premium\s*[:#-]?\s*([₹$]?\s*[\d,]+(?:\.\d+)?)",
        "coverage": r"Coverage\s*[:#-]?\s*(.+)"
    }

    result = {}

    for field, pattern in patterns.items():

        match = re.search(pattern, text, re.IGNORECASE)

        result[field] = match.group(1).strip() if match else None

    return result
