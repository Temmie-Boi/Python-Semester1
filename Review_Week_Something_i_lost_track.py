"""
Program ID: review
Purpose: to go over al  l of the term
Revision:
    Created by Lorenzo Duran in December 2025
"""

def my_method(test_parameter):
    print("Hello")
    if test_parameter == 12:
        raise Exception()
        print("world")
    test_number = 12
    try:
        print("alpha")
        my_method(test_number)
        print("beta")
    except Exception:
        print("gamma")
    finally:
        print("delta")

def my_print(message,n): # method that prints something
    while n > 0:
        print(message, end=" ")
        n -= 1


for i in range(0,10,2): # print off a number that starts at 0 and goes up by two until it hit 10
    print(i)

birth_month = input("Please input your birthday month: ") # input your month

match birth_month: # switch from java
    case "1"|"Jan": print("January")
    case "2" | "Feb": print("February")
    case "3"|"Mar": print("March")
    case "4" | "Apr" : print("April")
    case "5" | "May": print("May")
    case "6" | "Jun": print("June")
    case "7" | "Jul": print("July")
    case "8" | "Aug": print("August")
    case "9" | "Sep": print("September")
    case "10" | "Oct": print("October")
    case "11" | "Nov": print("November")
    case "12" | "Dec": print("December")
    case default: print("Default value")

my_print("a",4) # puts in the method and executes it


my_list = [10,20,30,40,50]

try:
    index = int(input("Please input your index: "))
    value = my_list[index]
    print(value)
except:
    print("Please input a valid index")



# my_method(12)




