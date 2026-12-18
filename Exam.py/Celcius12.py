
# Celsius to Fahrenheit using map()

def celcius(C):
    return (C*9/5)+32
C=[]
n=int(input("how many temperature you want to input"))
for i in range(n):
    i=float(input("input celcius to find"))
    C.append(i)
ferh=list(map(celcius,C))
print("Temperature in fer :",ferh)