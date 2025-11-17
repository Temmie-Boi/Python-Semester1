# Substrings

test = "Eat ice Cream!"

if "ice" in test:
    print("true")
else:
    print("false")

if "i" in test:
    print("true")
else:
    print("false")

if test.endswith("am"):
    print("true")
else:
    print("false")

if test.startswith("o"):
    print("true")
else:
    print("false")

print()



# Substrings pt 2

test2 = "xx oo xx oo xx"

index = test2.find("o")
print(index)

index = test2.find("yy")
print(index)

index = test2.find("xx", 4)
print(index)

index = test2.find("oo", 4, 7)
print(index)

print()

# r find is reverse, right to left instead of left to right
index = test2.rfind("o")
print(index)

index = test2.rfind("y")
print(index)

index = test2.rfind("xx", 4)
print(index)

index = test2.rfind("xx", 4, 9)
print(index)

print()
# extracting substrings

test3 = "cocoa beans"

print(test3[6:])
print(test3[0:5])
print(test3)

sub = test3[6:10]
print(sub)
print(test3)

print()

# Modifying Strings -> inserting substrings
name = "New City"
city = name[:4] + "York " + name[4:]
print(city)

print()

# Modifiying Strings -> Removing Substrings
pie = "cherry pie"
new_pie = pie.replace("cherry", "apple")
print(new_pie)

donut = "jelly filled donut"
new_donut = donut.replace("filled " , "")
print(new_donut)

candy = "bitter sweet coffee"
new_candy = candy[:7] + candy[13:]
print(new_candy)

print()

# Strip Function

greeting = " Hello World "
print(f">{greeting}<")
print(f">{greeting.strip()}<")
print(f">{greeting.lstrip()}<")
print(f">{greeting.rstrip()}<")
print(f">{greeting}<")
greeting = greeting.strip()
print(f">{greeting}<")

print()

# Splitting
values = "one two three"
tokens = values.split(" ")
print(tokens)
fruits = "apple,banana,cherry"
tokens = fruits.split(",")
print(tokens)

print()

# Splitting ->  Multiple Delimiters with Regex

import re
cars = "honda,ford:vw"
pattern = "[,:]"
tokens = re.split(pattern, cars)
print(tokens)
email = "joe@gmail.com"
pattern = "[@.]"
tokens = re.split(pattern, email)
print(tokens)