
from extraction.complaint import extract_complaint
from extraction.account_opening import extract_account_opening
from extraction.policy import extract_policy


def extract_information(category, text):

    if category == "complaint":
        return extract_complaint(text)

    elif category == "account_opening":
        return extract_account_opening(text)

    elif category == "policy":
        return extract_policy(text)

    return {}
