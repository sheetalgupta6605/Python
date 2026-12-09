
#STRING FUNCTIONS AND METHODS

name="Sheetal"

print(len(name))

print(name.endswith("l"))  #True
print(name.endswith("t"))   #False

print(name.startswith("SH"))  #False  (Case sensitive)
print(name.startswith("Sh"))  #True

friend = "navjot singh"
print(friend.capitalize())  #only first letter will be capitalized

print(friend.count("t")) #counts the number of occurences of the given character in a string

print(friend.title()) #capitalizes the first letter of each word in a string

print(name.find("tal"))  #returns the index of the first occurence of the given character in a string

print(name.index("tal")) 

'''
find() vs index()
--------------------------------------------------
Both return the index of the first occurrence
of a specified substring.

find()  : Returns -1 if substring is not found.
index() : Raises ValueError if substring is not found.

Example:
name = "harry"

name.find("r")  # 2
name.index("r") # 2
name.find("z")  # -1
name.index("z") # ValueError
''' 

print(name.replace("Sheetal","Rupali"))  #replaces the first occurence of the given substring with the new substring