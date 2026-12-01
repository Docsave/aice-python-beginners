# Age calculator
name = input("What is your name? ")
birth_year = int(input("What year were you born? "))

current_year = 2026
age = current_year - birth_year
next_birthday = (age + 1)

print("==========")
print(f"My profile")
print("==========")
print(f"Hello, {name}!")
print(f"You are currently {age} years old")
print(f"In your next birthday, you will be {next_birthday} years old")
print("===============================================")



