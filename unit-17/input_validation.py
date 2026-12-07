while True:
    valid_number = int(input("Enter Number (0-100): "))

    if 0 <= valid_number <= 100:
       print(f"Number Accepted: {valid_number}")
       break

    else:
        print("Invlid number!, Please enter value between 0 and 100.")


