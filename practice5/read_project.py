import json
from pathlib import Path

path = Path(__file__).parent / "config" / "project.json"

with open(path, encoding="utf-8") as file:
    project = json.load(file)

print("Название проекта:", project["name"])
print("Версия:", project["version"])
print("Количество возможностей:", len(project["features"]))
