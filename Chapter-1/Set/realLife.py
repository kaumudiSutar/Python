python ={"kaumudi","Shradha","Akshita","Nikita","Riddhi","Neha"}
java = {"kaumudi","Shradha","Nikita","Riddhi"}
print("Student in both courses: ",python.union(java))
print("student in only one java course: ",java)
print("student in only one java course: ",python)
print("student in both courses: ",python.intersection(java))
python.discard("Akshita")
print("after removing akshita from python course student remain: ",python)