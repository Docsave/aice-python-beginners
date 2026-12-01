# Registration form

name = input("What is your name: ")
date_of_birth = input("Date of birth: ")
GPA = float(input("GPA: "))
country = input("Country: ")

clean_name = name.strip().lower()
clean_country = country.strip().lower()

print("================")
print("You are welcome!")
print("================")
print(f"Name: {clean_name}")
print(f"Date of birth: {date_of_birth}")
print(f"GPA: {GPA}")
print(f"Country: {clean_country}")
print("================")

