import re
from backend.profile import update_profile, get_profile


def extract_profile(message):

    text = message.strip()

    # My name is Himanshu
    match = re.search(r"my name is (.+)", text, re.I)
    if match:
        update_profile("name", match.group(1).strip())

    # I study at XYZ
    match = re.search(r"i study at (.+)", text, re.I)
    if match:
        update_profile("college", match.group(1).strip())

    # My favorite color is Blue
    match = re.search(r"my favorite color is (.+)", text, re.I)
    if match:
        update_profile("favorite_color", match.group(1).strip())

    # My goal is...
    match = re.search(r"my goal is (.+)", text, re.I)
    if match:
        update_profile("goal", match.group(1).strip())

    return get_profile()