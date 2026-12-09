
# Q2. Write a program to fill the following letter
#     template with a name and date.

# letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|> '''

letter ='''
Dear <|Name|>,
You are selected!
<|Date|>
'''
print(letter.replace("<|Name|>","Sheetal").replace("<|Date|>","09 December, 2026"))

#Chaining method used 