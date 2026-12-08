import re

'''text = "My mobile number is 9876543210"

result = re.sub(r'\d', 'X', text)

print(result)'''

text="Python is easy. Python is powerful."

result = re.sub("python","java", text , count=1)
print (result)
