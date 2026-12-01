#by using iterative method
'''N = int(input("Enter any Number to find factorial of Number : "))
fact=1
for i in range (1,N+1):
    fact=fact*i
print("Factorial of Number",N,"is: ",fact)'''

#By using Recursive method

N = int(input("Enter any Number to find factorial of Number: "))
def factorial(N):
    if N == 0 or N == 1:
        return 1
    else:
        return N * factorial(N - 1)
fact = factorial(N)
print("Factorial of Number", N, "is:", fact)
