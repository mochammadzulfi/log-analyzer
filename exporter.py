import csv

def export_csv(summary):

    with open("report.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["Level", "Count"])

        for level, count in summary["levels"].items():
            writer.writerow([level, count])