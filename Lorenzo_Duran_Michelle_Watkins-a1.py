"""
Program ID: Lorenzo_Duran_Michelle_Watkins-a1
Programmer: Lorenzo Duran, Michelle Watkins
Reason: To simulate a seating chart/reservation program
History:
    Created November 2025
"""

"""
Original Code File:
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

from pathlib import Path  # Imported module for pathfinding: The module allows for the program to determine if the file provided is the correct file type

concert_hall = []  # Setting up the 2d List
# print(concert_hall) #confirm 2D list was made


concert_hall_rowcount = []  # setting up additional lists and strings needed

file_hall = input("Enter file name: ")  # Enter file name

file_path = Path(file_hall)  # Alias for pathfinding: Path() allows it to look and scan for a direct file on the computer using the input as a search term

if file_path.is_file():  # Confirms if it is a .txt file and sets up the list
    if file_path.suffix == ".txt":
        afile = open(file_hall)
        rawdata = afile.read()  # Transforms the raw data into usable string
        rawdata_split = rawdata.split("\n")  # Removes the \n making it legible
        filteredrawdatasplit = [item for item in rawdata_split if item != ""]  # Removes the empty space
        col_count = int(rawdata_split[0])  # Confirms column count
        row_count = int(rawdata_split[1])  # Confirms row count
        # print (row_count) Confirm row count worked
        # print (col_count) Confirm column count worked
        nseats = row_count  # Make row count into an integer for use
        ncols = col_count  # Make column count into an integer for use
        num_rows_to_add = nseats  # changes integer name for usability
        skipped_steps = 2  # sets number for rows and columns to be skipped
        print()  # empty line for readability

        for i in range(skipped_steps, len(filteredrawdatasplit),
                       nseats):  # Skipped steps is the starting point, the length of the data, and the size of the chunk
            chunk = filteredrawdatasplit[i:i + nseats]  # What each chunk comes from and ends at
            concert_hall.append(chunk)  # Adding the chunks to the list

        for chunk in concert_hall:  # Turns the list into a string to show the customer
            delimiter = ","  # sets the point for each row for each chunk using the delimiter to set chunk size
            show_concerthall = delimiter.join(chunk)  # makes each chunk into its own row

        for row_index, row in enumerate(
                concert_hall):  # gathers the numbers of row to allow the customer to see what row each seat is at

            numbered_row_string = f"Row {row_index + 1}: {','.join(row)}"  # Joins it so the row text and number can be in one place

            print(numbered_row_string)  # prints that


    else:
        print("Error in file name, exiting.")  # If the file is not a .txt file, it exits with a specific error.
        exit()


else:
    print("Error in loading file, exiting.")  # If it is not a file, it exits with a specific error
    exit()

run = True  # if false it stops
while run:
    print()
    print("Main Menu\n"
          "----------------------------------------------------\n"
          "1. Add New Reservation\n"
          "2. Edit Existing Reservation\n"
          "3. Cancel Reservation\n"
          "4. Display Seating Chart\n"
          "5. Save Reservation to a file\n"
          "6. Exit\n"
          "----------------------------------------------------")

    choice = input("Enter your choice: ")  # it's the choice
    if choice.isdigit() == False:  # If the choice is not a number it exits the program
        print("Error in choice, Selection is not a number. exiting.")
        exit()
    else:
        if choice == "1":  # Add new reservation
            addition_row = input("Enter your desired row number: ")
            addition_column = ""
            if addition_row not in numbered_row_string:  # If row does not match, it kicks out
                print("Error in adding new reservation, Row does not exist. exiting.")
            else:
                addition_column = input("Enter your desired seat number: ")
                if addition_column not in numbered_row_string:  # If column does not match, it kicks out
                    print("Error in adding new reservation, Column does not exist. exiting.")
                else:
                    addition_row_int = int(addition_row)  # turns to an integer
                    addition_column_int = int(addition_column)  # turns to an integer
                    real_addition_row_int = addition_row_int - 1  # subtracts one to line up with list because it starts at 0
                    real_addition_column_int = addition_column_int - 1  # subtracts one to line up with list because it starts at 0
                    addition_name = input("Enter your name: ")  # Data entry
                if addition_name.isdigit():  # If it is not a name, just a number entry, it rejects the entry
                    print("This is not a name. Exiting.")
                    print()
                else:
                    concert_hall[real_addition_row_int][real_addition_column_int] = addition_name  # Appends
                    print("Your reservation has been added!\n")
                # Reprints chart
                    for chunk in concert_hall:  # Turns the list into a string to show the customer
                        delimiter = ","  # sets the point for each row
                        show_concerthall = delimiter.join(chunk)  # makes each chunk into its own row

                    for row_index, row in enumerate(concert_hall):  # gathers the numbers of row to allow the customer to see what row each seat is at

                        numbered_row_string = f"Row {row_index + 1}: {','.join(row)}"  # Joins it so the row text and number can be in one place

                print(numbered_row_string)  # prints that.

        elif choice == "2":  # Edit Existing reservation
            editing_row = input("Enter your desired row number: ")
            editing_column = ""
            if editing_row not in numbered_row_string:
                print("Error in adding new reservation, Row does not exist. exiting.")
            else:
                editing_column = input("Enter your desired seat number: ")
            if editing_column not in numbered_row_string:
                print("Error in adding new reservation, Column does not exist. exiting.")
            else:
                editing_row_int = int(editing_row)  # turns to an integer
                editing_column_int = int(editing_column)  # turns to an integer
                real_editing_row_int = editing_row_int - 1  # subtracts one to line up with list because it starts at 0
                real_editing_column_int = editing_column_int - 1  # subtracts one to line up with list because it starts at 0
                editing_name = input("Enter your edited name: ")  # Data entry
                if editing_name.isdigit():  # If it is not a name, just a number entry, it rejects the entry
                    print("This is not a name. Reservation has not been edited. Exiting.")
                    print()
                else:
                    concert_hall[real_editing_row_int][
                        real_editing_column_int] = editing_name  # Appends the data entry to the correct spot
                    print("Your reservation has been edited!\n")  # Success notification

            # Reprints chart
            for chunk in concert_hall:  # Turns the list into a string to show the customer
                delimiter = ","  # sets the point for each row
                show_concerthall = delimiter.join(chunk)  # makes each chunk into its own row

            for row_index, row in enumerate(
                    concert_hall):  # gathers the numbers of row to allow the customer to see what row each seat is at

                numbered_row_string = f"Row {row_index + 1}: {','.join(row)}"  # Joins it so the row text and number can be in one place

                print(numbered_row_string)  # prints that


        elif choice == "3":  # Cancel Reservation
            removing_row = input("Enter your desired row number: ")
            removing_column = ""
            if removing_row not in numbered_row_string:
                print("Error in removing reservation, Row does not exist. exiting.")
                print()
            else:
                removing_column = input("Enter your desired seat number: ")
                if removing_column not in numbered_row_string:
                    print("Error in removing reservation, Column does not exist. exiting.")
                    print()
                else:
                    removing_row_int = int(removing_row)  # turns to an integer
                    removing_column_int = int(removing_column)  # turns to an integer
                    real_removing_row_int = removing_row_int - 1  # subtracts one to line up with list because it starts at 0
                    real_removing_column_int = removing_column_int - 1  # subtracts one to line up with list because it starts at 0
                    removing_name = removing_column_int  # Matches removal spot with seat number
                    concert_hall[real_removing_row_int][real_removing_column_int] = str(removing_name)  # Appends change
                    print("Your reservation has been removed!\n")  # Success notification

            # Reprints chart
            for chunk in concert_hall:  # Turns the list into a string to show the customer
                delimiter = ","  # sets the point for each row
                show_concerthall = delimiter.join(chunk)  # makes each chunk into its own row

            for row_index, row in enumerate(
                    concert_hall):  # gathers the numbers of row to allow the customer to see what row each seat is at

                numbered_row_string = f"Row {row_index + 1}: {','.join(row)}"  # Joins it so the row text and number can be in one place

                print(numbered_row_string)  # prints that

        elif choice == "4":  # Display seating chart

            for row_index, row in enumerate(
                    concert_hall):  # gathers the numbers of row to allow the customer to see what row each seat is at

                numbered_row_string = f"Row {row_index + 1}: {','.join(row)}"  # Joins it so the row text and number can be in one place

                print(numbered_row_string)  # prints that

        elif choice == "5":  # Save reservation to a file # writes a new file
            file = open(file_hall, "w")

            file.write(str(col_count) + "\n")
            file.write(str(row_count) + "\n")

            for row in concert_hall:
                for seat in row:
                    file.write(str(seat) + "\n")

            file.close()
            print("Seating Chart saved to file.")

        elif choice == "6":  # exit
            print("Exiting...")
            exit()

        else:  # Any other number exits the program with a message saying it is not part of the menu
            print("Number does not exist in menu. Exiting.")
            exit()