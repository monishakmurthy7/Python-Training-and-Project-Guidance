student = {
    "name": "Ananya",
    "course": "Python",
    "score": 88
}

print(student["name"])
student["score"] = 92
student["city"] = "Bengaluru"

for key, value in student.items():
    print(f"{key}: {value}")

print("Course exists:", "course" in student)

# Exercise: store item names and prices in a dictionary and calculate the total.
