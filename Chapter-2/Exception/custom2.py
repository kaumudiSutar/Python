def checkage(age):
    if age < 0:
        raise ValueError("Age Can't be negative")
    return age

try:
    checkage(5)

except ValueError as e:
    print("Error:", e)

finally:
    print("code executed")