import re

log_pattern = r"\[(.*?)\]\s(\w+)\s(.*)"

def parse_line(line):
    match = re.match(log_pattern, line)

    if match:
        return {
            "timestamp": match.group(1),
            "level": match.group(2),
            "message": match.group(3)
        }

    return None