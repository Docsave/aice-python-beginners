applicant_name = input("Enter your name: ")
age = int(input("Enter your age: "))
owns_laptop = input("Do you own a laptop? (yes/no): ").lower()
gpa = float(input("Enter your GPA: "))

laptop_status = "Available" if owns_laptop == "yes" else "Not Available"

if age >= 23 and gpa >= 3.5 and owns_laptop == "yes":
    decision = "Fully accepted"
elif age >= 23 and gpa >= 3.0:
    decision = "Provissionary Admitted"
elif age <= 23 or gpa <= 3.0:
    decision = "Sorry, Not Admitted"
else:
    decision = "Try again"

print("==========ADMISSION PORTAL==========")
print(f"Name: {applicant_name}")
print(f"Age: {age}")
print(f"GPA: {gpa}")
print(f"Laptop Status: {laptop_status}")
print(f"Admission Decision: {decision}")
print("====================================")


