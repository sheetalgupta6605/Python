'''
A. Union
Returns all unique elements from both sets.

B. Intersection
Returns common elements from both sets.

C. Difference
Returns elements present in the first set
but not in the second set.
'''
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
c = {4, 5}
print(a.union(b))
print(a.union(b).union(c))
print(a.intersection(b))
print(a.difference(b))

'''
issubset()   : All elements exist in another set.
issuperset() : Contains all elements of another set.
isdisjoint() : No common elements.
'''
d={7,9}
print("Subset:",a.issubset(b)) 
print(c.issubset(b))
print(b.issuperset(a) ) 
print(a.isdisjoint(c) ) 
print(d.isdisjoint(a))