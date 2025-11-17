"""
Program ID: lists
Programmer: Lorenzo Duran
Reason: To explain how lists work
History:
    Created November 2025
"""

# The general Structure for a list is shown below
list_name = [1, 2, 3]

# Lists are indexed Which means evert item in the array has an address
print(list_name)

# for a Spefific item you can use the "print(list_name[index])"
# indexes go list[0,1,2,3..etc]

# to print without the square bracket you can use a for statment
for i in list_name:
    print(i, end="")
    print()

# Heres a fun example :D
fruits = ["apple", "banana", "orange"]

for index, fruits in enumerate(fruits):
    print(f"The index is:{index}, Fruit is: {fruits}")

# to replace something it can be a
list_name[1] = 100
print(list_name)  # Kaboomy look, index 2 is now 100 compared to the 2 it was before, cool right?

# THERES MORE :D
list_name.remove(100)  # this removes the element that i ask it to remove
print(list_name)

list_name.pop(0)  # this removes the index i ask it to
print(list_name)

list_name.clear()  # this clears the whole list
print(list_name)

list_name.append(1)  # this adds something
print(list_name)

list_name.insert(2, 4)  # Index than object, so it adds something to index 2, object is 4
print(list_name)

test_list = [4, 5, 2, 6]
print(test_list)  # uh oh, unsorted 3:
test_list.sort()  # lo and behold, this sorts the algorithm

print(test_list)  # sorted :3

# check out lists slide 16, seems interesting.
# if Rhys doesnt shut the fuck up about how much of a "good girl" i am she's going to get strangled
# if she doesnt show up to class this is not a piece of evidence.

print(len(test_list))  # displays the length of the list.

test_list.reverse()
print(test_list)  # reverses the list

print(test_list.count(2))  # shows how much times 2 has come up (once in this case)

# YOU CAN MIX DATATYPES IN LISTS WHAT
sales = ["Rob", 250, 125, 325, 500]
print(sales)

sum = 0
for element in sales[1:]:  # start at one can add something at the end of the colon to make it a range
    sum += element
print(f"{sales[0]}: {sum}")

# THATS SICKKKKKKKK, apparently i am very easy to impress.

# 2d lists

students = [ # it has rows and columns now
    ["Hank", 23, 32],
    ["Tom", 19, 23],
    ["Susie", 27, 33]
]

print(students) # Print with brackets
print("Length:", len(students))

for row in students: # How to remove the brackets
    for element in row:
        print(element, end=' ')
    print()

print()
students[1][0] = "Ron" # you can replace the name

for row in students:
    for element in row:
        print(element, end=' ')
    print()

# THATS ALL FOR LISTS

