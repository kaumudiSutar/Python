import pymongo

# Establish connection
con=pymongo.MongoClient("mongodb://localhost:27017/")
db=con["College"]
col=db["Student59"]
# col.insert_one({"name":"Kaumudi","age": 24})
# print("One Record Inserted")
# col.insert_many([{"name":"Nikita","age":25},{"name":"Riddhi","age":22}])
# print("all record inserted")
# print("All records")
# for i in col.find():
#     print(i)
# print("Find One")
# print(col.find_one({"name":"Kaumudi"}))
# col.update_one({"name":"Priya"},
#                {"$set":{"age":27}})
# print("Record updated")
# col.insert_many([{"age":27},
#                 {"$set":{"age":22}}])
# print("updated many record")
# col.delete_one({"name":"Priya"})
# print("Deleted One record")
col.delete_many({"age":27})
print("record deleted")
con.close()