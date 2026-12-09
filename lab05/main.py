from logstats import count_levels, top_errors, format_report


def main():
    file_name = input().strip()

    try:
        with open(file_name, encoding="utf-8") as f:
            counts = count_levels(f)
    except FileNotFoundError:
        print("Файл не найден")
        return

    with open(file_name, encoding="utf-8") as f:
        errors = top_errors(f, 3)

    total_parsed = (
            counts.get("DEBUG", 0) +
            counts.get("INFO", 0) +
            counts.get("WARNING", 0) +
            counts.get("ERROR", 0) +
            counts.get("BROKEN", 0)
    )
    total_errors = counts.get("ERROR", 0)
    total_broken = counts.get("BROKEN", 0)

    print(total_parsed)
    print(total_errors)
    print(total_broken)

    report_text = format_report(counts, errors)
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report_text)


if __name__ == "__main__":
    main()