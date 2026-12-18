# str1 = input("Enter a string: ")

# result = ""

# for i in str1:
#     if i not in "aeiouAEIOU":
#         result = result + i

# print("String after removing vowels:", result)

str = input("Enter a String: ")

vowels = "aeiouAEIOU"
result = ""

for i in str:
    if i not in vowels:
        result = result + i

print("String After removing vowels:", result)