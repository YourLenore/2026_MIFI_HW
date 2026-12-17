
from membership import Membership


def main():
    # Оформление абонемента Ольге
    olga = Membership("Ольга", 10)
    print(olga)

    # Покупка занятий и посещение клуба
    olga.buy(5)
    olga.visit("01.12")
    olga.visit("03.12")

    print(olga)
    print("Посещения:", olga.get_log())

    # Оформление абонемента Ивану
    ivan = Membership("Иван")
    print(ivan)

    # Попытка посещения без занятий
    try:
        ivan.visit("04.12")
    except ValueError as error:
        print(f"Ошибка: {error}")

    # Попытка купить ноль занятий
    try:
        ivan.buy(0)
    except ValueError as error:
        print(f"Ошибка: {error}")

    # Проверка защиты количества занятий
    for value in [-3, "много", 2.5]:
        try:
            olga.visits = value
        except ValueError as error:
            print(f"Защита: {error}")

    print(olga)

    # Попытка оформить некорректный абонемент
    try:
        petr = Membership("Пётр", -5)
    except ValueError as error:
        print(f"Абонемент не оформлен: {error}")

    # Попытка подделать историю посещений
    history = olga.get_log()
    history.append("31.12")

    print("Посещения:", olga.get_log())

    # Проверка первоначального кода
    print(olga.check_code("0000"))

    # Попытка прямого доступа к скрытому полю
    try:
        print(olga.__code)
    except AttributeError as error:
        print(f"Ошибка: {error}")

    # Просмотр внутренних полей объекта
    print(olga.__dict__)

    # Изменение кода
    olga.change_code("0000", "2024")
    print(olga.check_code("2024"))

    # Попытка использовать неверный старый код
    try:
        olga.change_code("0000", "1234")
    except ValueError as error:
        print(f"Ошибка: {error}")

    # Попытка установить некорректный новый код
    try:
        olga.change_code("2024", "abcd")
    except ValueError as error:
        print(f"Ошибка: {error}")

    # Подарочные занятия от клуба
    olga.visits += 2
    print("Подарок от клуба!", olga)


if __name__ == "__main__":
    main()
