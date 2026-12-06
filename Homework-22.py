#T-1
student = {
    "name": "Ali",
    "age": 17,
    "city": "Tashkent"
}
print(student["name"])


#T-2
car = {
    "brand": "BMW",
    "year": 2022
}
car["color"] = "blue"
print(car)


#T-3
person = {
    "name": "Vali",
    "age": 18,
    "city": "Samarkand"
}
person["age"] = 20
print(person)
#T-4
user = {
    "username": "admin",
    "password": "12345",
    "email": "admin@gmail.com"
}
user.pop("password")
print(user)


#T-5
fruit = {
    "a": "apple",
    "b": "banana",
    "c": "cherry"
}

#T-5
for value in fruit.values():
    print(value)


#T-6
grades = {
    "Ali": 80,
    "Vali": 90,
    "Hasan": 70,
    "Husan": 100
}

#T-6
print(sum(grades.values()))
#T-7
students = {
    "Ali": 75,
    "Vali": 90,
    "Hasan": 65,
    "Husan": 85,
    "Sardor": 95
}

# 80 va undan yuqori ball olganlarni yangi dictionaryga joylaymiz
new_students = {}

for name, ball in students.items():
    if ball >= 80:
        new_students[name] = ball

# Natijani chiqaramiz
print(new_students)
