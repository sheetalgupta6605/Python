'''
list :A list is an ordered collection of elements that can
store values of different data types.

'''
friends=["Apple","Orange",5,345.06,False,"Aakash","Rohan"] 
print(friends[0])
print(friends)


friends[0]="Grapes"  #Unlike Strings , lists are mutable
print(friends[0])
print(friends)
print(friends[1:4])