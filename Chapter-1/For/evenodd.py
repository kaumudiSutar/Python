'''n=int(input("Enter range of even odd no: "))
even=[]
odd=[]
for i in range(1,n):
    if i%2==0:
       print("even",i)
    elif i%2!=0:
        print("odd",i)'''

even = 0
odd = 0
for i in range(1, 11):
    if i % 2 == 0:
        print(i, end="")
        even += 1
    else:
        print(i, end="")
        odd += 1

print()
print("odd no =", odd)
print("even no =", even)