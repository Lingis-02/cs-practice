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
    counts = {"BROKEN": 0}
    for level in ("DEBUG", "INFO", "WARNING", "ERROR"):
        counts[level] = 0

    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
            counts[event["level"]] += 1
        except ValueError:
            counts["BROKEN"] += 1

    return counts


def top_errors(lines: Iterable[str], n: int) -> list[list]:
    error_counts = {}

    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
        except ValueError:
            continue
        if event["level"] == "ERROR":
            msg = event["message"]
            error_counts[msg] = error_counts.get(msg, 0) + 1


    sorted_errors = sorted(error_counts.items(), key=lambda x: (-x[1], x[0]))
    return [[msg, count] for msg, count in sorted_errors[:n]]


def format_report(counts: dict, errors: list[list]) -> str:
    res = ["Отчёт по журналу", ""]

    for level in sorted(counts.keys()):
        res.append(f"{level}: {counts[level]}")
        res.append("")
    lines.append("Частые ошибки:")
    for msg, count in errors:
        lines.append(f"- {msg} — {count}")
    return "\n".join(lines) + "\n"