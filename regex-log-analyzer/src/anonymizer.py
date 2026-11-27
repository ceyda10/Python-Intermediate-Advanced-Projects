import re
from src.patterns import EMAIL_PATTERN, PHONE_PATTERN


def anonymize_logs(lines):
    cleaned_lines = []
    for line in lines:
        masked_line = re.sub(EMAIL_PATTERN, "[EMAIL_HIDDEN]", line)
        masked_line = re.sub(PHONE_PATTERN, "[PHONE_HIDDEN]", masked_line)
        cleaned_lines.append(masked_line)
    return cleaned_lines