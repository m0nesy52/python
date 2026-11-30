# пользователь вводит гос номер машины, км и расход топлива.
# можно добавть несколько машин, километраж и расход топлива норма расхода 5л/100км если расход больше чем норма, с помощью декоратора сделать предупреждение о перерасходе
# в файл должны выводиться все тс с расходом

cars = {}
obsh = [0, 0]

def log_cars(filename):
    def decorator(func):
        def wrapper(*args):
            res = rushod / km * 100
            obsh[0] = obsh[0] + rushod
            obsh[1] = obsh[1] + km
            with open(filename, 'a', encoding='utf-8') as file:
                file.write(f"Гос. номер машины: {args[0]}, | Количество потраченного топлива: {args[1]}, | Километраж {args[2]} | Расход топлива на 100км {res}\n")
                if res > 5:
                    file.write("Перерасход топлива!\n\n")
            return res
        return wrapper
    return decorator

@log_cars("cars.txt")
def add_cars(num, rushod, km):
    if num not in cars:
        cars[num] = rushod / km * 100
    else:
        cars[num] = (rushod / km + cars[num]) / 2 * 100
    return cars[num]

while True:
    num = input("Введите гос. номер машины(если закончили то напишите выход): ")
    if num == "выход":
        break
    else:
        rushod = int(input("Введите количетво потраченного топлива: "))
        km = int(input("Введите километраж: "))
    print(add_cars(num, rushod, km))   

with open("cars.txt", "a", encoding='utf-8') as file:
    file.write(f"Общее количество потраченного тполива: {obsh[0]}\n")
    file.write(f"Общее расстояние: {obsh[1]}")