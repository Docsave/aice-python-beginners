name = input("What is your name: ")
score = float(input("Enter your exam score: "))

if score >= 90:
    grade = "A"
    message = "Excellent!"
elif score >= 80:
     grade = "B"
     message = "Very good"
elif score >= 60:
     grade = "C"
     message = "Good"
elif score >= 50:
     grade = "D"
     message = "pass"
else:
    grade = "F"
    message = "Fail"
print(f"Name: {name}")
print(f"Score: {score}")
print(f"Grade: {grade}")
print(f"Message: {message}")




