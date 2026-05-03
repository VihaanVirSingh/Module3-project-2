print("Hello welcome to the best file reading program ever!")
print("Please select a method to read the file:")
print("Enter file name: ")
FName = input()

import os
if not os.path.isfile(FName):
    print(f"Error: The file '{FName}' does not exist.")
    exit()
#rf 1
def RF1():
    f = open(FName, "r")
    print(f.read())
    f.close()
    
#rf 2
def RF2():
    with open(FName, "r") as f:
        print( f.read())
        
#rf 3
def RF3():
    f = open(FName, "r")
    lines = f.readlines()
    for line in lines:
        print(line)
    f.close()
    
#rf 4
def RF4():
    with open(FName, "r") as f:
        lines = f.readlines()
        for line in lines:
            print(line)


print()
print("1. Method 1: Using open() and close()")
print("2. Method 2: Using with statement")  
print("3. Method 3: Using open() and close() with readlines()")
print("4. Method 4: Using with statement with readlines()")
print()

choice = input("Enter your choice (1-4): ")

if choice == "1":
    RF1()
elif choice == "2":
    RF2()
elif choice == "3":
    RF3()
elif choice == "4":    
    RF4()
else:
    print("Invalid choice. Please select a number between 1 and 4.")
    exit()