cohort = [
        {"name": "saviour", "score": 97},
        {"name": "raodat", "score": 89},
        {"name": "ogomeh", "score": 92},
        {"name": "azees", "score": 95},
        {"name": "choicy", "score": 87},
]

total = 0

for person in cohort:
    total += person["score"]
average = total / len(cohort)

sorted_cohort = sorted(cohort, key=lambda
person: person["name"])

print(f"Total: {total}")
print(f"Average: {average:.2f}")

print("\n----SORTED NAMES:----")

for person in sorted_cohort:
    print(person["name"])

