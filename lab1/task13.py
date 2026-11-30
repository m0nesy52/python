s = input("Введите набор чисел: ").split()
nums = []
for i in s:
    nums.append(float(i))
if len(nums) == 0:
    print("Вы ничего не ввели")
else: 
    uniq = []
    repeat = []
    chet = []
    nechet = []
    neg = []
    drob = []

    sum = 0
    max_ = nums[0]
    min_ = nums[0]

    for i in nums:
        k = 0
        for j in nums:
            if j == i:
                k += 1

        if k == 1:
            if i not in uniq:
                uniq.append(i)
        else:
            if i not in repeat:
                repeat.append(i)

        if i % 2 == 0:
            if i not in chet:
                chet.append(i)
        else:
            if i not in nechet:
                nechet.append(i)

        if i < 0:
            if i not in neg:
                neg.append(i)

        if int(i) != i:
            if i not in drob:
                drob.append(i)

        if i % 5 == 0:
            sum += i

        if i > max_:
            max_ = i

        if i < min_:
            min_ = i 

print (f"Список уникальных элементов: {uniq}")
print (f"Список повторяющихся элеменитов: {repeat}")
print (f"Список четных элементов: {chet}")
print (f"Список нечетных элементов: {nechet}")
print (f"Список отрицательных чисел: {neg}")
print (f"Список чисел с плавающей точкой: {drob}")
print ("Сумма всех чисел, кратных 5: ", sum)
print ("Маскимальное число: ", max_)
print ("Минимальное число: ", min_)