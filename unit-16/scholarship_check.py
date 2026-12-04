name = input("Enter your name: ")
age = int(input("Enter your age: "))
score = float(input("Enter your score: "))

if age >=25 and score >= 60:
    message = "Congratulations! you qualify for the scholarship"
else:
    message = "Sorry, you are not qualified for the scholarship"
print(message)
