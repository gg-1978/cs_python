
# List = [] ordered and changeable
# Set = {} unoredered and immutabel. Can add/remove though. No duplicates.
# Tuple = () ordred and unchangeable. Dupliuctes OK.

fruits = ["apple", "orange", "banana", "coconut"]

# print(fruits[0])

# print(dir(fruits))
# print (help(fruits))
# print(len(fruits))

fruits.append("pineapple")
print(fruits)
fruits.remove("orange")
print(fruits)
fruits.insert(0, "kiwi")
print(fruits)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)


# for fruit in fruits:
#     print(fruits)
