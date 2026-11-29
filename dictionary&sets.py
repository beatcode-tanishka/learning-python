 # dictionary

dict = {
    "name" : "tanishka",
    "age" : 18,
    "birthdate" : "19/11/2008",
    "town" : "shirpur",
    "is teenager" : True,
}
print(dict)
print(dict["name"])

null_dict = {}
print(null_dict)

# nested dictionary

student = {
    "name" : "tanishka",
    "subjects" : {
        "maths" : 8,
        "SPC" : 26,
        "BEE&DE" : 12,
        "biology" : 27,
        "EG" : 3,
    }
}
print(student)
print(student["subjects"])
print(student["subjects"]["biology"])

# dictionary methods
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))
print(student.get("name2"))

collection = { 1, 2, 3, 4}
print(collection)
print(type(collection))

ideas = {}
print(ideas)
print(type(ideas))

menu = set()
print(menu)
print(type(menu))

# set methods

collection.add(5)
print(collection)

collection.remove(2)
print(collection)

collection.clear()
print(collection)

# practice 1

dict1 = {
    "cat" : "an animal" ,
    "table" : "a furniture",
    "python" : "a programming language",
}
print(dict1)