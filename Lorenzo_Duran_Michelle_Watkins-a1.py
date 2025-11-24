"""
Orignal Code File:
4
5
James
2
3
4
5
1
Chris
3
4
Leon
1
2
Sara
4
5
1
2
3
Ryan
5
"""

from pathlib import Path # the module imported to do advanced file searching


concert_hall = [] # permanant list
file_hall = input("Enter file name: ") # inputting the name of the file

file_path = Path(file_hall) # Path finding to find the file requested

if file_path.is_file(): # checks if the file is an actual name
    if file_path.suffix == ".txt": # checks if it is a .txt file
        afile = open(file_path, "r")  # opens the file
    else:
        print("Error in file name, exiting.") # kicks out if it is not a .txt file
        exit()


else:
    print("Error in loading file, exiting.1") # kicks out if not a file
    exit()

nrows = afile.readline() # rows
ncols = afile.readline() # columns

for i in range(int(nrows)):
    my_row = [] # temporary list
    for j in range(int(ncols)):
        my_row.append(afile.readline()) # temporarily reads the row,
    concert_hall.append(my_row) # adds the temp row into a main one
afile.close() # close the file

# print(concert_hall) -> just to check to see if it imported correctly

run = True # if false it stops
while run:
    print("Main Menu\n"
          "----------------------------------------------------\n"
          "1. Add New Reservation\n"
          "2. Edit Existing Reservation\n"
          "3. Cancel Reservation\n"
          "4. Display Seating Chart\n"
          "5. Save Reservation to a file\n"
          "6. Exit\n"
          "----------------------------------------------------")

    choice = input("Enter your choice: ") # its the choice

    if choice == "1": # Add new reservation
        print("test")

    elif choice == "2": # Edit Existing reservation
        print("test2")

    elif choice == "3": # Cancel Reservation
        print("test3")

    elif choice == "4": # Display seating chart
        for row in concert_hall:
            for element in row:
                print(element, end='')

    elif choice == "5": # Save reservation to a file
        afile = open(demoFile, "w") # opens it again, this time writing

        afile.write(nrows) # takes the row
        afile.write(ncols)  # takes the column

        for row in concert_hall: # i used ai because my fuckass forgot how to structure a for loop
            for seat in row:
                afile.write(seat)

        afile.close() # close

    elif choice == "6": # exit
        exit() # exits the program


