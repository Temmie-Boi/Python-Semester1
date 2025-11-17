"""
Program ID: FileIO
Programmer: Lorenzo Duran
Reason: To explain how fileIO works
History:
    Created November 2025
"""

# I stopped giving a fuck awhile ago, anywho

# why do we want files, to keep the shit saved.

# we gotta open a file to read it

# aFile = open("Demo.txt") would be the command i think

demoFile = r"C:\PROG1926\data\demo.txt" # assign
afile = open(demoFile, "r") # open it to read it
print(afile.read()) #im gonna hope this works
afile.close()

