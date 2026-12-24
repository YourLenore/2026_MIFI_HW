import requests

URL = "http://127.0.0.1:5000/accounts"

passed = 0
failed = 0


def check(name, response, expected, condition=True):
    global passed, failed

    if response.status_code == expected and condition:
        print(f"[OK] {name} — {response.status_code}")
        passed += 1
    else:
        print(f"[FAIL] {name}")
        print(f"  Ожидалось: {expected}")
        print(f"  Получено: {response.status_code}")
        print(f"  Ответ: {response.text}")
        failed += 1


# PUT — полная замена счета
print("\n=== ТЕСТИРОВАНИЕ PUT ===")

data = {
    "type": "savings",
    "owner": "Анна",
    "balance": 6200,
    "goal": 50000,
}

response = requests.put(f"{URL}/1", json=data)

check(
    "Полная замена счета",
    response,
    200,
    response.status_code == 200
    and response.json()["id"] == 1
    and response.json()["owner"] == "Анна"
    and response.json()["type"] == "savings"
    and response.json()["balance"] == 6200
    and response.json()["goal"] == 50000,
)

response = requests.put(f"{URL}/99", json=data)
check("Несуществующий счет", response, 404)

response = requests.put(f"{URL}/1", json={**data, "balance": -100})
check("Отрицательный баланс", response, 400)

# PATCH — частичное изменение счета
print("\n=== ТЕСТИРОВАНИЕ PATCH ===")

response = requests.patch(f"{URL}/1", json={"owner": "Анна Иванова"})

check(
    "Изменение имени владельца",
    response,
    200,
    response.status_code == 200
    and response.json()["owner"] == "Анна Иванова"
    and response.json()["id"] == 1
    and response.json()["balance"] == 6200
    and response.json()["goal"] == 50000,
)

response = requests.patch(f"{URL}/1", json={"goal": 100000})

check(
    "Изменение цели накопления",
    response,
    200,
    response.status_code == 200
    and response.json()["goal"] == 100000
    and response.json()["owner"] == "Анна Иванова",
)

response = requests.patch(
    f"{URL}/1",
    json={"owner": "Анна Петрова", "goal": 150000},
)

check(
    "Одновременное изменение двух полей",
    response,
    200,
    response.status_code == 200
    and response.json()["owner"] == "Анна Петрова"
    and response.json()["goal"] == 150000,
)

response = requests.patch(f"{URL}/99", json={"owner": "Анна"})
check("Несуществующий счет", response, 404)

response = requests.patch(f"{URL}/1", json={"owner": ""})
check("Пустое имя владельца", response, 400)

response = requests.patch(f"{URL}/1", json={"owner": 123})
check("Некорректный тип имени", response, 400)

response = requests.patch(f"{URL}/4", json={"goal": 50000})
check("Цель для обычного счета", response, 400)

response = requests.patch(f"{URL}/1", json={"goal": -500})
check("Отрицательная цель", response, 400)

# DELETE — закрытие счета
print("\n=== ТЕСТИРОВАНИЕ DELETE ===")

response = requests.delete(f"{URL}/99")
check("Несуществующий счет", response, 404)

response = requests.delete(f"{URL}/1")
check("Закрытие счета с деньгами", response, 409)

response = requests.delete(f"{URL}/7")
check("Закрытие пустого счета", response, 204, response.text == "")

response = requests.get(URL)

check(
    "Проверка удаления счета",
    response,
    200,
    response.status_code == 200
    and all(account["id"] != 7 for account in response.json()),
)

# Итог тестирования
print("\n=== РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ ===")
print(f"Всего проверок: {passed + failed}")
print(f"Успешно: {passed}")
print(f"Ошибок: {failed}")

if failed == 0:
    print("Все тесты успешно пройдены!")
else:
    print("Необходимо исправить ошибки.")

