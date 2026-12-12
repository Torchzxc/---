import sqlite3

db = sqlite3.connect(":memory:")
cursor = db.cursor()

cursor.execute("CREATE TABLE users (name TEXT UNIQUE)")

cursor.executemany(
    "INSERT INTO users VALUES (?)",
    [("Alice",), ("O'Neil",)]
)

print("Учебная база SQLite создана")
print("Количество пользователей: 2")
print()

def search_user(username):
    cursor.execute(
        "SELECT name FROM users WHERE name = ?",
        (username,)
    )

    result = cursor.fetchone()

    if result:
        print("Пользователь найден:", result[0])
    else:
        print("Пользователь не найден:", username)

print("Тест 1. Существующий пользователь")
search_user("Alice")

print("Тест 2. Несуществующий пользователь")
search_user("Bob")

print("Тест 3. Имя с кавычкой")
search_user("O'Neil")

cursor.execute("SELECT COUNT(*) FROM users")
print("Количество записей после проверки:", cursor.fetchone()[0])

db.close()
print("Проверка завершена")
