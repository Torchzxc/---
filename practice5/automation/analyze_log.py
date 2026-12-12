import sys
from pathlib import Path
from collections import Counter

def analyze_log(filename):
    try:
        lines = Path(filename).read_text(
            encoding="utf-8-sig"
        ).splitlines()

        levels = Counter(
            line.split()[0] for line in lines if line.strip()
        )

        print("Результаты анализа журнала")
        print("Всего записей:", sum(levels.values()))
        print("INFO:", levels["INFO"])
        print("WARNING:", levels["WARNING"])
        print("ERROR:", levels["ERROR"])

    except FileNotFoundError:
        print("Ошибка: файл не найден:", filename)
        return 1

    return 0

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "events.txt"
    sys.exit(analyze_log(filename))
