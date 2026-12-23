# базовый класс игровой предмет(атрибуты название вес прочность(0-100))
# если прочность 0 прдмет нельзя использовать
# классы наследники оружие броня и зелье
# оружие добавить урон при использовании снижается прочность
# бронязащита при получении урона поглощает часть урона и теряет прочность
# зелье количество полностью все восстанавливает
# ПЕРСОНАЖ АКТИВИРУЕТ ПРЕДМЕТ ИЗ СЛОТА ОРУЖИЕ НАНОСИТ УРОН, БРОНЯ ПОГЛАЩАЕТ УРОН, ЗЕЛЬЕ ВОССТАНАВЛИВАЕТ ПРОЧНОСТЬ
# сделать меню и интерфейс
# класс персонаж
# сделать логичсеки верно обрабоать исключения

class Item:
    def __init__(self, name, weight, pr):
        self.name = name
        self.weight = weight
        self.pr = pr

    def check_status(self):
        return f"Ваш предмет: {self.name}. Вес: {self.weight}. Прочность: {self.pr}"

class Sword(Item):
    def __init__(self, name, weight, pr, dmg):  
        super().__init__(name, weight, pr)
        self.dmg = dmg

    def check_status(self):
        return f"Ваше оружие {self.name}. Вес: {self.weight}. Прочность: {self.pr}. Урон: {self.dmg}"

    def damage(self):
        if self.pr <= 0:
            print("Ваше оружие сломалось")
            return
        self.pr -= 5
        print(f"Нанесен урон в размере {self.dmg}, Прочность меча {self.pr}")
        if self.pr <= 0:
            print("Ваше оружие сломалось")

    def heal_pr(self):
        self.pr = 100
        print("Прочность восстановлена")

class Arrmor(Item):
    def __init__(self, name, weight, pr, take_dmg):
        super().__init__(name, weight, pr)
        self.take_dmg = take_dmg

    def check_status(self):
        return f"Ваша броня: {self.name}. Вес: {self.weight}. Прочность: {self.pr}. Защита: {self.take_dmg}"

    def take_damage(self):
        if self.pr <= 0:
            print("Ваша броня сломалась")
            return
        self.pr -= 5
        print(f"Заблокирован урон в размере {self.take_dmg}. Текущая прочность {self.pr}")
        if self.pr <= 0:
            print("Ваша броня сломалась")

    def heal_pr(self):
        self.pr = 100
        print("Прочность восстановлена")

class Poison(Item):
    def __init__(self, name, weight, pr, count):
        super().__init__(name, weight, pr)
        self.count = count

    def check_status(self):
        return f"Ваше зелье: {self.name}. Вес: {self.weight}. Количество: {self.count}"

    def use_poison(self, arrmor, sword):
        if self.count <= 0:
            print("У вас нет зелий")
        else:
            self.count -= 1
            print("Вы использовали зелье")
            if sword is not None:
                sword.heal_pr()
            if arrmor is not None:
                arrmor.heal_pr()
class Person:
    def __init__(self):
        self.inv = []

    def add_sword(self, sword):
        self.inv.append(sword)

    def add_arrmor(self, arrmor):
        self.inv.append(arrmor)

    def add_poison(self, poison):
        self.inv.append(poison)

    def get_item(self, item_type):
        for item in self.inv:
            if isinstance(item, item_type):
                return item
        return None

    def attack(self):
        sword = self.get_item(Sword)
        if sword is None:
            print("У вас нет оружия")
            return
        sword.damage()

    def defence(self):
        arrmor = self.get_item(Arrmor)
        if arrmor is None:
            print("У вас нет брони")
            return
        arrmor.take_damage()

    def us_pois(self):
        poison = self.get_item(Poison)
        if poison is None:
            print("У вас нет зелий")
            return
        sword = self.get_item(Sword)
        arrmor = self.get_item(Arrmor)
        poison.use_poison(arrmor, sword)

    def check_inv(self):
        if not self.inv:
            print("Инвентарь пуст")
            return
        for index, item in enumerate(self.inv, 1):
            print(f"{index}. {item.check_status()}")


my_person = Person()

sword1 = Sword("Меч", 15, 100, 12)
arrmor1 = Arrmor("Железная", 20, 100, 10)
poison1 = Poison("Лечение", 1, 100, 3)

my_person.add_sword(sword1)
my_person.add_arrmor(arrmor1)
my_person.add_poison(poison1)

while True:
    print("Меню")
    print("1. Добавить оружие")
    print("2. Добавить броню")
    print("3. Добавить зелье")
    print("4. Посмотреть весь инвентарь")
    print("5. Аттаковать")
    print("6. Защищаться")
    print("7. Применить зелье")
    print("0. Выход")

    s = int(input("Выберите пункт из списка "))

    if s == 1:                                                                                                                                                                                                                                                                                                                                                                                              
        name = input("Введите название ")
        weight = int(input("Введите вес(число) "))
        pr = int(input("Введите прочность(0-100) "))
        dmg = int(input("Введите урон оружия "))

        new_sword = Sword(name, weight, pr, dmg)
        my_person.add_sword(new_sword)

    elif s == 2:
        name = input("Введите название ")
        weight = int(input("Введите вес(число) "))
        pr = int(input("Введите прочность(0-100) "))
        defence = int(input("Введите защиту "))

        new_arrmor = Arrmor(name, weight, pr, defence)
        my_person.add_arrmor(new_arrmor)

    elif s == 3:
        name = input("Введите название ")
        weight = int(input("Введите вес(число) "))
        pr = int(input("Введите прочность(0-100) "))
        count = int(input("Введите количество(число) "))

        new_poison = Poison(name, weight, pr, count)
        my_person.add_poison(new_poison)

    elif s == 4:
        my_person.check_inv()

    elif s == 5:
        my_person.attack()

    elif s == 6:
        my_person.defence()

    elif s == 7:
        my_person.us_pois()

    elif s == 0:
        print("Программа завершена")
        break

    else:
        print("Введите правильный пункт")