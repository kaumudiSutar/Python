student = {"ABC": [10, 20, 30],"PQR": [50, 60, 70],"XYZ": [30, 20, 80]}

for name, marks in student.items():
    avg = sum(marks) / len(marks)
    print(name, "Average marks:", avg)

    if avg >=90:
        print(name,"You got a Grade")
    elif avg>=60:
        print(name,"You got b grade")
    else:
        print(name,"you got C grade")


