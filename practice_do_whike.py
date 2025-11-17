def triangle(base, height):
    return print(base*height)

def circle(radius):
    return print(f"{3.14*radius*radius:,.1f}")

run = True
while(run == True):
    print("Select An Option \n1.Find the area of a triangle\n2.Find the area of a Cirlce\n3.Exit")
    keyboard = int(input())

    if keyboard == 1:
        base = int(input("Enter a base: "))
        height = int(input("Enter a height: "))
        triangle(base,height)
    elif keyboard == 2:
        radius = int(input("Enter a radius: "))
        circle(radius)
    else:
        run = False
        break