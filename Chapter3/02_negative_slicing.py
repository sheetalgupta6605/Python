
'''
String slicing: String slicing is used to extract a portion of a string.

start : Starting index (included).
end   : Ending index (excluded).
'''

name="Sheetal"
print(name[0:3]) 

print(name[3])

print(name[-4:-1])

'''
A skip value (step) determines the interval between
selected characters.

Syntax:
string[start:end:step]

'''
word = "Sheetal"
print(word[0:6:2])

'''
Note: [::-1] reverses a string.

'''
print(name[::-1])