import os
from logstats import count_levels, top_errors, format_report


def main():
    file_name = input().strip()

    try:
        with open(file_name, encoding="utf-8") as f:
            counts = count_levels(f)
    except FileNotFoundError:
        print("Файл не найден")
        return

    counts = count_levels(lines)
    error = top_errors(lines, 3)

    total_parsed = counts["DEBUG"] + counts["INFO"] + counts["WARNING"] + counts["ERROR"]
    total_errors = counts["ERROR"]
    total_broken = counts["BROKEN"]

    print(total_parsed)
    print(total_errors)
    print(total_broken)

    report_text = format_report(counts, errors)
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report_text)


if __name__ == "__main__":
    main()