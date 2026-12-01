'''num=int(input("Enter any No to division by zero : "))
num1=0
try:
    result=num/num1
except ZeroDivisionError:
    print("You can't divide any no by zero")
else:
    print(result)
finally:
    print("Program exicuted")'''

'''numbers = [10, 20, 36, 43, 50, 67]
m = [x for x in numbers if x == max(numbers)]
for i in m:
    print(i)
print(*m)'''

'''student = {
    "name": "Kaumudi",
    "age": 22,
    "city": "Satara"
}
for i in student:
    print(i)
for i in student.items():
    print(i)
for i in student.values():
    print(i)'''

'''student = {
    "num1": [10,3,80,50,78,45,55],
    "num2": [10,3,81,51,78,46],
}'''

s1={10,20,40,50}
s2={40,70,20,40}
s3=s1.union(s2)
print(*s3)
print(s1|s2)

    