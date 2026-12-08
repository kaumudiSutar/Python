'''import re

text = "Hello Python, Python is easy"

result = re.search("Python", text)

if result:
    print("Pattern found")
    print(result.group())
else:
    print("Pattern not found")'''

'''import re

text = "My age is 25 and salary is 30000"

result = re.search(r'\d+', text)

print(result.group())'''

import re

text="My roll No is 1234 and clg name is viit"

result=re.search(r'\d+',text)
print(result.group())
print(result.start())
print(result.end())
print(result.span())

