scores = [90, 80, 70, 65, 60, 50, 49, 40]

passed = 0
failed = 0
total = 0

for score in scores:
    total += score

    if score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 65:
        grade = "C"
    elif score >= 55:
        grade = "D"
    elif score >= 50:
        grade = "E"
    else:
        grade = "F"

        if score >= 50:
            passed +=1
        else:
            failed +=1

        print(f"Score: {score}, Grade: {grade}")

    average = total / len(scores)

    print("\n---Performance Summary---")
    print(f"Number of student passed: {passed}")
    print(f"Number of student failed: {failed}")
    print(f"Average score {average:.2f}")



