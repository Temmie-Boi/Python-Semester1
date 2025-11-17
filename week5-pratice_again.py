"""
starting_number = int(input("Please Enter a starting number:"))
ending_number = int(input("Please Enter a ending number:"))

while(starting_number <= ending_number):
   print(starting_number, end=" ")
   starting_number += 1
"""

"""
import random

random_number = random.randint(1,10)
guess_number = int(input("Please Enter a guess between 1-10: "))
while(random_number != guess_number):
    if random_number > guess_number:
        print("You guessed too low")
    elif random_number < guess_number:
        print("You guessed too high")
    elif random_number == guess_number:
        print("You guessed correctly")
    guess_number = int(input("Please Enter a guess between 1-10: "))
"""

"""
import random
### 2: Magic 8 Ball
magic_advice = 0
next_question = ""
answer_tuple = ["All signs point to yes", "It's possible", "Seems unlikely", "Very unlikely"]
while True:
    print("Ask me any question")
    input()
    magic_advice = random.randint(0, 3)
    print(answer_tuple[magic_advice])
    next_question = input("Would you like to ask another question? (y/n): ")
    print()
    if next_question == "n":
        break
print()
"""