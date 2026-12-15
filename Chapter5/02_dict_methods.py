
marks={
    "Sheetal":90,
    "Navjot":94,
    "Rupali":90,
    0:"Sheetal"
}

# print("Items:",marks.items())
# print("Keys:",marks.keys())
# print("Values:", marks.values())

# marks.update({"Navjot":92,"Renuka":100}) #updating and adding values
# print(marks)

# d = {} #Empty dictionary
# print(d)
# del (marks[0])
# print (marks)
print(marks.get("Sheetal"))

''' 
if key doesnot exist , in dictionary it gives: KeyError
as while using get it gives None .

d["age"]        # KeyError
d.get("age")    # None (get() is useful when a key might not exist.)
'''

print(marks.get("Hello"))
print(marks["Hello"])

'''
Duplicate keys
d = {"a": 10, "a": 20}
print(d)    # {'a': 20}

The latest value replaces the previous value.

->Duplicate values are allowed.
'''