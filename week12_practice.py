run = True
counter = -1
total = 0
average = 0

while (run):
    number_entered = int(input("please input number"))
    counter += 1
    if number_entered == 0:
        average = total / counter
        print(f"average is {average:.2f}")
        run = False

    else:
        total = number_entered + total

