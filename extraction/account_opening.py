
import re


def extract_account_opening(text):

    patterns = {
        "applicant_name": r"Applicant\s*Name\s*[:#-]?\s*(.+)",
        "account_number": r"Account\s*(?:No|Number)\s*[:#-]?\s*([A-Z0-9-]+)",
        "account_type": r"Account\s*Type\s*[:#-]?\s*(.+)",
        "application_date": r"Application\s*Date\s*[:#-]?\s*([0-9/-]+)"
    }

    result = {}

    for field, pattern in patterns.items():

        match = re.search(pattern, text, re.IGNORECASE)

        result[field] = match.group(1).strip() if match else None

    return result
