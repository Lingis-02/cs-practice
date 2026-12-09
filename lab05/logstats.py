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
    counts = {}
# "DEBUG", "INFO", "WARNING", "ERROR"
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
            counts[event["level"]] = counts.get(event["level"], 0) + 1
        except ValueError:
            counts["BROKEN"] = counts.get("BROKEN", 0) + 1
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
    all_levels = ("BROKEN", "DEBUG", "ERROR", "INFO", "WARNING")
    res = ["Отчёт по журналу", ""]
    for level in all_levels:
        res.append(f"{level}: {counts.get(level, 0)}")
    res.append("")
    res.append("Частые ошибки:")
    for msg, count in errors:
        res.append(f"- {msg} — {count}")
    return "\n".join(res) + "\n"