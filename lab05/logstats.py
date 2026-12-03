from typing import Iterable


def parse_event(line: str) -> dict:
    line = line.strip()
    if not line:
        raise ValueError("Empty line")

    parts = line.split(maxsplit=2)
    if len(parts) < 3:
        raise ValueError(f"Invalid line format: {line}")

    time, level, message = parts
    if level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
        raise ValueError(f"Unknown level: {level}")

    return {
        "time": time,
        "level": level,
        "message": message
    }


def count_levels(lines: Iterable[str]) -> dict:
    counts = {
        "BROKEN": 0,
        "DEBUG": 0,
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    for line in lines:
        try:
            event = parse_event(line)
            level = event["level"]
            counts[level] += 1
        except ValueError:
            counts["BROKEN"] += 1

    return counts


def top_errors(lines: Iterable[str], n: int) -> list[list]:
    error_counts = {}

    for line in lines:
        try:
            event = parse_event(line)
            if event["level"] == "ERROR":
                msg = event["message"]
                error_counts[msg] = error_counts.get(msg, 0) + 1
        except ValueError:
            continue

    sorted_errors = sorted(error_counts.items(), key=lambda x: (-x[1], x[0]))
    return [[msg, count] for msg, count in sorted_errors[:n]]


def format_report(counts: dict, errors: list[list]) -> str:
    result = "Отчёт по журналу\n\n"

    for level in sorted(counts.keys()):
        result += f"{level}: {counts[level]}\n"

    result += "\nЧастые ошибки:\n"

    if not errors:
        result += "- Нет ошибок\n"
    else:
        for msg, count in errors:
            result += f"- {msg} — {count}\n"

    return result


# def format_report(counts: dict, errors: list) -> str:
#     lines = []
#     lines.append("Отчёт по журналу")
#     lines.append("")
#
#     levels = ["BROKEN", "DEBUG", "ERROR", "INFO", "WARNING"]
#     for level in levels:
#         lines.append(level + ": " + str(counts[level]))
#
#     lines.append("")
#     lines.append("Частые ошибки:")
#
#     if len(errors) == 0:
#         lines.append(" - Нет ошибок")
#     else:
#         for item in errors:
#             msg = item[0]
#             count = item[1]
#             lines.append(" - " + msg + " — " + str(count))
#
#     lines.append("")
#     lines.append("Уровни — по алфавиту, в конце текста перевод строки.")
#
#     report_text = ""
#     for line in lines:
#         report_text = report_text + line + "\n"
#
#     return report_text