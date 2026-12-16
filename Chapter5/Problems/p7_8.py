# 7. If the names of 2 friends are same; what will happen to the program in problem 6?

d={}

name=input("Enter your name: " )
lang=input("Enter your favourite language: ")
d.update({name:lang})

name=input("Enter your name: " )
lang=input("Enter your favourite language: ")
d.update({name:lang})

name=input("Enter your name: " )
lang=input("Enter your favourite language: ")
d.update({name:lang})

name=input("Enter your name: " )
lang=input("Enter your favourite language: ")
d.update({name:lang})

print(d)

'''
Answer: If two friends have the same name, Python updates the existing key with the latest value because dictionaries do not allow duplicate keys. The previous value is overwritten.

'''
#  If languages of two friends are same; what will happen to the program in problem 6?
'''
-> if values are same but keys are different that should not effect the program .

Answer: If two friends have the same favourite language, the program will work normally because Python dictionaries allow duplicate values but do not allow duplicate keys.

'''