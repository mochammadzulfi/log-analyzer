from parser import parse_line
from analyzer import LogAnalyzer
from report import print_report
from chart import show_chart
from exporter import export_csv

analyzer = LogAnalyzer()

with open("logs/server.log") as file:

    for line in file:

        log = parse_line(line)

        if log:
            analyzer.process(log)

summary = analyzer.summary()

print_report(summary)

show_chart(summary["levels"])

export_csv(summary)