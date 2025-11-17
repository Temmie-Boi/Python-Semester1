#Program ID: Week 5 pratice
#Purpose: To help me to learn the week 5 content
#Revision History:
#   created Sept 2025 by Lorenzo Duran

for i in range(10,30,3):
    print(i,end="\t")

print()
print()
for i in range(1,7,1):
    if i%2==0:
        print(f"{i} is an even number")
    else:
        print(f"{i} is an odd number")


print()

stars = "*"
input_user = int(input("Please enter a number: "))
for i in range(1,input_user):
    print(f"{stars}")
    stars += "*"

