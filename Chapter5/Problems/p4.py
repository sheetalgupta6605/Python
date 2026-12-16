#  What will be the length of following set s:
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') # length of s after these operations?

s = set()
s.add(20)
s.add(20.0)
s.add('20') # length of s after these operations?
print(len(s))

'''
Answer: 2 , Because python shows equality of 1 and 1.0 (int, float) .  
Remember: A set stores equal values only once, even if their data types are different.
'''