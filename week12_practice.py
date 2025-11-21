run = True
counter = -1
total = 0
average = 0
number_list = []

while (run):
    number_entered = int(input("please input number"))
    number_list.append(number_entered)
    counter += 1
    if number_entered == 0:
        average = total / counter
        print(f"average is {average:.2f}")
        for i in number_list:
            print(i, end=" ")
        run = False

    else:
        total = number_entered + total

