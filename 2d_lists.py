import random
numbers = []

for i in range(0,3):
    rand = random.randint(1,20)
    rand2 = random.randint(1,20)
    rand3 = random.randint(1,20)
    rand4 = random.randint(1,20)
    rand5 = random.randint(1,20)
    numbers.append([rand,rand2,rand3,rand4,rand5])

for row in numbers:
    for element in row:
        print(element, end=' ')
    print()

counter = 0
sum = 0
high = 0
for col in numbers[0:3][0:5]:
    for row2 in numbers[0:3][counter]:
        high = max(high, row2)
        sum += row2
    counter += 1
print(f"The highest value is: {high} ")
print(f"The Sum of all numbers is: {sum}")



print()








