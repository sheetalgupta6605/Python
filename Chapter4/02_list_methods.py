'''
5. LIST METHODS
sort()
append()
reverse()
insert()
pop()
remove()

->original list is changing here.....
'''

l1=["Apple","Orange",5,345.06,False,"Aakash","Rohan"] 
l1.append("Happy")
print(l1)

l2=[2,3,5,62,5,2,5,21]
l2.sort()  #only on numeric values
print(l2)

l1.insert(3,"List And Tuples")  #insert value at some particular index
print(l1)

l1.reverse()
print(l1)

value=l1.pop(0)  # poping element from particular index
print(value)  
print(l1)


print(l2)
l2.remove(2) #Remove first occurrence of value.
print(l2)