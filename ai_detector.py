import re

def analyze_response(text):
    patterns = [
        r"sql syntax",
        r"mysql_fetch",
        r"ORA-",
        r"UNEXPECTED",
        r"warning.*mysql"
    ]

    for pattern in patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False