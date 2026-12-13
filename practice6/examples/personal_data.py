user = {
    "name": "Иванов Иван Иванович",
    "phone": "+7 (000) 123-45-67",
    "email": "student@example.com",
    "age": 22,
    "city": "Екатеринбург",
    "request": "Ошибка запуска программы",
    "id": 1001
}

print("ИСХОДНЫЕ ДАННЫЕ")
print("-" * 40)

for key, value in user.items():
    print(key, ":", value)

protected = user.copy()

protected["phone"] = "+7 (***) ***-**-67"
protected["name"] = "User_1001"
protected["age"] = "18-25"

del protected["city"]
del protected["email"]

print()
print("ДАННЫЕ ПОСЛЕ ОБРАБОТКИ")
print("-" * 40)

for key, value in protected.items():
    print(key, ":", value)

print()
print("Обработка завершена")
