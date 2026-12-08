'''import re

text = "I have 10 apples and 20 mangoes"

result = re.findall(r'\d+', text) #(\d+) used to check number integer and more than 1

print(result)'''

'''import re

text = "My mobile numbers are 9876543210 and 8765432109"

result = re.findall(r'\d{10}', text)

print(result)'''

'''import re

text = "Python is easy and Python is powerful"

result = re.findall(r'Python', text)

print(result)'''


'''import re

text = "Contact us at abc@gmail.com or xyz@yahoo.com"

pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

result = re.findall(pattern, text)

print(result)'''

import re

text = "My mobile numbers are 9876543210 and 8765432109"

result = re.findall(r'\d{10}', text)

print(result)
