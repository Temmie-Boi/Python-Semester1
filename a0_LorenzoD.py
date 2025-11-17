#Program ID: a0 Lorenzo D
#Purpose: Helps the user perform various tasks
#Revision History:
#   created Sept 2025 by Lorenzo Duran

def multiplying_numbers(number1, number2):
    """
    Mutliplies numbers 1 and 2
    :param number1:
    :param number2:
    :return:
    """
    return number1*number2

def adding_numbers(number1, number2, number3):
    """
    Adds Numbers 1, 2 and 3
    :param number1:
    :param number2:
    :param number3:
    :return:
    """
    return number1+number2+number3

def merging_names(first,last):
    return print(first, last)

number1 = int(input("Please enter a number: "))
number2 = int(input("Please enter a number: "))
number3 = int(input("Please enter a number: "))

first = input("Please enter a first name: ")
last = input("Please enter a last name: ")

multiplying_numbers(number1, number2)
merging_names(first, last)
print(f"{number1} x {number2} =", multiplying_numbers(number1, number2))
print(f"{number1} + {number2} + {number3} =", adding_numbers(number1, number2, number3))

