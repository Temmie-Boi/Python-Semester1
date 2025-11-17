# ProgramID: Week3
# Purpose: to demostrate if/else statements
#

points = int(input("Please enter a whole number (no decimals): "))
level= int(input("Please enter a level between 1-5: "))

if level > 4:
    print()
    print("Bonus Achieved")
    points*=2
else:
    print("No Bonus")
print(f"total points: {points:,.0f}")