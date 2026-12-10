
import re


def extract_complaint(text):

    patterns = {
        "complaint_id": r"Complaint\s*(?:ID|No|Number)\s*[:#-]?\s*([A-Z0-9-]+)",
        "customer_name": r"Customer\s*Name\s*[:#-]?\s*(.+)",
        "complaint_date": r"Complaint\s*Date\s*[:#-]?\s*([0-9/-]+)",
        "issue": r"Issue\s*[:#-]?\s*(.+)"
    }

    result = {}

    for field, pattern in patterns.items():

        match = re.search(pattern, text, re.IGNORECASE)

        result[field] = match.group(1).strip() if match else None

    return result
