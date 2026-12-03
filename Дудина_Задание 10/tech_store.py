
# Класс товара
class Device:
    # Общая скидка для всех товаров
    discount = 0

    # Инициализация товара
    def __init__(self, name, brand, price, count=1):
        self.name = name
        self.brand = brand
        self.price = price
        self.count = count

    # Расчёт цены со скидкой
    def final_price(self):
        return self.price * (100 - Device.discount) // 100

    # Строковое представление товара
    def __str__(self):
        return f"{self.name} {self.brand} — {self.final_price()} руб., {self.count} шт."


# Класс магазина
class Store:
    # Инициализация магазина
    def __init__(self, name):
        self.name = name
        self.devices = []

    # Добавление товара
    def add(self, device):
        self.devices.append(device)

    # Поиск товара по названию
    def find(self, name):
        for device in self.devices:
            if device.name == name:
                return device

        return None

    # Продажа товара
    def sell(self, name, count=1):
        device = self.find(name)

        if device is None:
            raise ValueError(f"товара «{name}» нет в магазине")

        if device.count < count:
            raise ValueError(
                f"«{name}»: в наличии только {device.count} шт."
            )

        device.count -= count

        return device.final_price() * count

    # Получение списка товаров в наличии
    def in_stock(self):
        available = []

        for device in self.devices:
            if device.count > 0:
                available.append(device)

        return available

    # Передача товара в другой магазин
    def transfer(self, name, other):
        device = self.find(name)

        if device is None:
            raise ValueError(f"товара «{name}» нет в магазине")

        self.devices.remove(device)
        other.add(device)

    # Строковое представление магазина
    def __str__(self):
        return f"{self.name}: товаров {len(self.devices)}"


# Основная программа
def main():
    # Создание магазина
    store = Store("ТехноМир")

    # Добавление товаров
    store.add(Device("Смартфон", "Samsung", 30000, 5))
    store.add(Device("Ноутбук", "Lenovo", 65000, 2))
    store.add(Device("Наушники", "Sony", 8000, 10))
    store.add(Device("Телевизор", "LG", 45000, 3))
    store.add(Device("Планшет", "Apple", 55000))

    print(store)

    # Сортировка товаров по цене
    print("\nТовары по цене:")
    for device in sorted(store.devices, key=lambda d: d.final_price()):
        print(f"  {device}")

    # Сортировка товаров по бренду
    print("\nТовары по бренду:")
    for device in sorted(store.devices, key=lambda d: d.brand):
        print(f"  {device}")

    # Продажа товаров
    print()

    payment = store.sell("Наушники", 3)
    print(f"Продали наушники, к оплате: {payment} руб.")

    payment = store.sell("Планшет")
    print(f"Продали планшет, к оплате: {payment} руб.")

    # Обработка исключений
    print()

    try:
        store.sell("Планшет")
    except ValueError as error:
        print(f"Ошибка: {error}")

    try:
        store.sell("Фотоаппарат")
    except ValueError as error:
        print(f"Ошибка: {error}")

    # Вывод товаров в наличии по названию
    print("\nВ наличии:")

    for device in sorted(store.in_stock(), key=lambda d: d.name):
        print(f"  {device}")

    # Установка общей скидки
    Device.discount = 20

    print("\nЧёрная пятница, скидка 20%")

    payment = store.sell("Смартфон", 2)
    print(f"Продали два смартфона, к оплате: {payment} руб.")

    # Создание филиала
    branch = Store("ТехноМир на Ленина")

    # Передача товара в филиал
    store.transfer("Телевизор", branch)

    # Вывод информации о магазинах
    print()
    print(store)
    print(branch)

    for device in branch.devices:
        print(f"  {device}")


# Запуск программы
if __name__ == "__main__":
    main()
