#  Can you change the values inside a list which is contained in set S?
# s = {8, 7, 12, "Harry", [1,2]}

s={8,7,12,"Harry",[1,2]}
print(s)

'''
Answer: TypeError: unhashable type: 'list' , 
No, because a list cannot be stored inside a set. Lists are mutable and unhashable, whereas set elements must be hashable. Moreover, sets are unindexed, so their elements cannot be accessed or modified using an index.
'''