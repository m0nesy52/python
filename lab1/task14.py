s1 = input("Введите первых набор чисел: ").split()
nums1 = set()
for i in s1:
    nums1.add(i)    

s2 = input("Введите второй набор чисел: ").split()
nums2 = set()
for i in s2:
    nums2.add(i)    

both = nums1 & nums2
nab1 = nums1 - nums2
nab2 = nums2 - nums1
ob = (nums1 | nums2) - both

print(f"Числа, которые присутствуют в обоих наборах одновременно: {both}")
print(f"Числа из первого набора, которые отсутствуют во втором: {nab1}")
print(f"Числа из второго набора, которые отсутствуют в первом: {nab2}")
print(f"Числа из обоих наборов, за исключением чисел, найденных в пункте 1: {ob}")