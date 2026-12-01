# converting converter
amount = float(input("How much dollar do you want to convert: $" ))

naira_to_dollar = (amount * 1359.03)
cedis_to_dollar = (amount * 11.95)

print(f"Amount equivilent to naira: NGA {naira_to_dollar:,.2f}")
print(f"Amount equivilent to cedis: GHA {cedis_to_dollar:,.2f}")


