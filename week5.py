#Program ID: Week 5
#Purpose: To help me to learn the week 5 content
#Revision History:
#   created Sept 2025 by Lorenzo Duran

# coin toss
"""
import random

coin_toss = random.randint(1, 2)

guess = input(str("We'll be playing coin toss. Guess a number either heads or tails: "))
print()
print(coin_toss)

if coin_toss == 1 and guess == "heads":
    print("Yay! You were right, it's Heads!")
elif coin_toss == 2 and guess == "tails":
    print("Yay! You were right, it's Tails!")
elif (coin_toss == 1 or coin_toss == 2) and (guess != "heads" and guess != "tails"):
    print("Sorry, you didn't follow instructions.")
else:
    print("Oops, you guessed wrong. Try again next time.")
"""


# Random Numbers
"""
import random
rand_int = random.randint(1, 5)
print(f"The Random Number is: {rand_int}")
"""


# Do while statements
"""
count = 0
while True:
    print(count)
    count +=  1
    if count >5:
        break
"""

# For statment
"""
print()
for i in range(5):
    print(f"sentinel is {i}")

print()
for i in range(10,15):
    print(f"sentinel is {i}")

print()
for i in range(10,25,2):
    print(f"sentinel is {i}")

print()
for i in range(25,10,-2):
    # print(f"sentinel is {i}")
    print(i,end="\t")

"""

# Example of a while loop
"""
count = 0
while count < 5:
    print(count)
    count += 1
"""
