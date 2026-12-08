#4. Write a python program to print the contents of a directory using the os module. Search online for the function which does that.

import os

#Specify the directory you want to list
directory_path = "C:/Users/sheet/OneDrive/Desktop/CODING"

'''
directory_path = r"C:\Users\sheet\OneDrive\Desktop\CODING\Chapter1"

* r represents a raw string, which prevents Python from interpreting backslashes (\) as escape sequences.

'''

#list all the files and directories in the specified path
contents= os.listdir(directory_path)

#Print each file and directory name
for item in contents:
    print(item)


#============================================================================

#we can also use this 

# import os 

# directory_path=os.path.dirname(__file__)
# for item in os.listdir(directory_path):
#     print(item)