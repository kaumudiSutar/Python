def numbers():
    num=int(input("Enter how many numbers you want to input : "))
    for i in range (1,num+1):
        num = int(input("Enter a number: "))
        yield num
total = 0
count = 0
for i in numbers():
    total=total+i
    count=count+1

if total!= 0:
    avg=total/count
    print("average of the numbers:",avg)
else:
    print("you cant find out average of number zero")

