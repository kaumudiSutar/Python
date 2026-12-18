# def check_prime(num):
#     if num <= 1:
#         return False

#     for i in range(2, num):
#         if num % i == 0:
#             return False

#     return True


# n = int(input("Enter a number: "))

# if check_prime(n):
#     print(n, "is a Prime Number")
# else:
#     print(n, "is not a Prime Number")
def prime(x):
    if x <= 1:
        return "Not Prime"

    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            return "Not Prime"

    return "Prime"

print(prime(10))