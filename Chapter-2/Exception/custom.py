#custom exception creation
class AgeInvalidException(Exception):
    #pass
    print(" ")

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise AgeInvalidException("Age is invalid. You must be 18 or above.")
    else:
        print("You are eligible.")

except AgeInvalidException as e:
    print("Exception:", e)
