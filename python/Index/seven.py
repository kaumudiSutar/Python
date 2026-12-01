str1 = input("Enter a string: ")

result = ""

for i in str1:
    if i not in "aeiouAEIOU":
        result = result + i

print("String after removing vowels:", result)