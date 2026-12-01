n = int(input("How many numbers do you want? "))

previous = 0

for i in range(1, n + 1):
    current = i
    sum = current + previous

    print("Current Number:", current,
          "Previous Number:", previous,
          "Sum:", sum)

    previous = current