marks=int(input("Enter your marks= "))
if marks>= 90:
    print("Outstanding..")
elif marks<= 80 and marks>=70:
    print ("Amazing..")
elif marks<=69 and marks>=35:
    print ("Very Good..")
elif marks<=34 and marks>0:
    print ("Better luck next time")
else:
    print("Enter Valid Marks")