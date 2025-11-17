#Program ID: week4-test
#Purpose: Reviews functions with professor (to be used in conjunction with the lecture)
#Revision History:
#   created Sept 2025 by Lorenzo Duran

def conestoga_headings():
    """
    prints out the conestoga college banner
    :return:
    """
    print("Conestoga College, \n108 University Ave East \nWaterloo, Ontario, \nN1R 414 \n\n")

def multiplying_numbers(number1, number2, number3, number4):
    """
    prints out the multiplication of two numbers
    :param number1:
    :param number2:
    :param number3:
    :param number4:
    :return:
    """
    return number1*number2*number3*number4

conestoga_headings()

number_input1 = int(input("Please Enter a number: "))
number_input2 = int(input("Please Enter another number: "))
number_input3 = int(input("Please Enter another another number: "))
number_input4 = int(input("Please Enter another another another number: "))


awnser = multiplying_numbers(number_input1, number_input2, number_input3, number_input4)

print(f"The answer is: {awnser:,.2f}")