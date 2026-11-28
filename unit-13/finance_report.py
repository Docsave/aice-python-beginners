capital = 250000 # Naira invested
rate = 0.08        # %8 annual interest
years = 5
expenses = [45000, 30000, 25000, 15000]

total_expenses = sum(expenses)
average_expenses = total_expenses / len(expenses)

import math
savings = capital * math.pow(1 + rate, years)
interest_earned = savings - capital

# Report
print(f"Capital Invested: NGN{capital:,.2f}")
print(f"Total Expenses: NGN{total_expenses:,.2f}")
print(f"Average Expenses: NGN{average_expenses:,.2f}")
print(f"Savings: NGN{savings:,.2f}")
print(f"Interest Earned: NGN{interest_earned:,.2f}")
print(f"Investment grows to: NGN{savings:.2f}")



