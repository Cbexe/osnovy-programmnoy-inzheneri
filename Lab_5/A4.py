from collections import Counter
from pathlib import Path
import re
import sys


def decode_rle(sequence):
    return re.sub(r"([3-9])([A-Z])", lambda match: match[2] * int(match[1]), sequence)


def read_proteins(path):
    proteins = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            name, organism, sequence = line.split("\t")
            proteins.append((name, organism, decode_rle(sequence)))
    return proteins


def process_command(fields, proteins, by_name):
    operation, *args = fields

    if operation == "search":
        fragment = decode_rle(args[0])
        matches = [
            f"{organism}: {name}"
            for name, organism, sequence in proteins
            if fragment in sequence
        ]
        return [f"search {fragment}", *(matches or ["NOT FOUND"])]

    if operation not in ("diff", "mode"):
        raise ValueError(f"Неизвестная команда: {operation}")

    if operation == "diff":
        first, second = args
        lines = [f"diff {first} / {second}", "amino-acids difference:"]
    else:
        name, = args
        lines = [f"mode {name}", "amino-acid occurs:"]

    missing = [name for name in dict.fromkeys(args) if name not in by_name]
    if missing:
        return lines + ["MISSING: " + ", ".join(missing)]

    if operation == "diff":
        left, right = by_name[first], by_name[second]
        differences = abs(len(left) - len(right))
        differences += sum(a != b for a, b in zip(left, right))
        return lines + [str(differences)]

    counts = Counter(by_name[name])
    most_common = min(counts, key=lambda letter: (-counts[letter], letter))
    return lines + [f"{most_common}: {counts[most_common]}"]


def write_report(directory):
    proteins = read_proteins(directory / "sequences.txt")
    by_name = {}
    for name, organism, sequence in proteins:
        by_name.setdefault(name, sequence)

    command_text = (directory / "commands.txt").read_text(encoding="utf-8-sig")
    commands = [line.split("\t") for line in command_text.splitlines() if line.strip()]
    lines = ["Аль-фиди Нассер", "Генетический поиск"]
    for number, fields in enumerate(commands, 1):
        heading, *result = process_command(fields, proteins, by_name)
        lines.extend(["-" * 40, f"{number:03d} {heading}", *result])

    output = directory / "genedata.txt"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    try:
        output = write_report(directory)
    except (OSError, ValueError) as error:
        sys.exit(f"Ошибка: {error}")
    print(f"Отчёт записан в {output}")
