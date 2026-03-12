def print_report(summary):

    print("\n=== LOG SUMMARY ===\n")

    levels = summary["levels"]

    total = sum(levels.values())

    print("Total Logs :", total)

    for level, count in levels.items():
        print(f"{level:8} : {count}")

    print("\nTop Errors:")

    for msg, count in summary["top_errors"]:
        print(f"{msg} ({count}x)")