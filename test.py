nums = [9, 3, 3, 10, 5, 57]
print(nums)

nums.sort()
print(nums)

nums.sort(reverse=True)
print(nums)

func = lambda x: x**2
print(func(2))

add = lambda a,b: a+b
print(add(13,20))

people = [
    ["Sara", True, 29],
    ["Kimberly", False, 58],
    ["Marisa", True, 10],
    ["Patrick", True, 35],
    ["Whitney", False, 4]
]
people.sort(key=lambda x: (x[1],x[2]), reverse=True)
print(people)