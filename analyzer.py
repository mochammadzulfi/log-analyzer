from collections import Counter

class LogAnalyzer:

    def __init__(self):
        self.level_count = Counter()
        self.error_messages = Counter()

    def process(self, log):

        level = log["level"]
        message = log["message"]

        self.level_count[level] += 1

        if level == "ERROR":
            self.error_messages[message] += 1

    def summary(self):

        return {
            "levels": self.level_count,
            "top_errors": self.error_messages.most_common(5)
        }