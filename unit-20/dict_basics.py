student = {
        "name": "Saviour", "course": "Python programming", "country": "Nigeria", "age": 33, "ctiy": "Port harcourt"
        }

print(f"Name: {student["name"]} | Course: {student["course"]} | Country: {student["country"]}")

print(student.get("GPA", "NOT FOUND"))
