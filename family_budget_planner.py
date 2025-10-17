print("=== Family Budget===")
family = input("Family name: ")
income = int(input("Monthly income: "))
mortgage = int(input("Mortgage/Rent: "))
insurance = int(input("Insurance: "))
car = int(input("Car payment: "))
utilities = int(input("Utilities: "))
groceries = int(input("Groceries: "))
childcare = int(input("Childcare: "))
activities = int(input("Family activities: "))
vacation_fund = int(input("Current vacation fund: "))
vacation_target = int(input("Vacation cost target: "))
months = int(input("Months until vacation: "))
total_expenses = mortgage + insurance + car + utilities + groceries + childcare + activities
monthly_savings = income - total_expenses
savings_rate = (monthly_savings * 100) // income
projected_fund = vacation_fund + (monthly_savings * months)
total_needed = vacation_target - vacation_fund
monthly_needed = total_needed // months
monthly_shortfall = monthly_savings - monthly_needed
total_shortfall = projected_fund - vacation_target


print("\n--- Family Budget Report ---")
print("Family name:", family)
print("Total monthly expenses:", total_expenses)
print("Monthly savings potential:", monthly_savings)
print("Savings rate (%):", savings_rate)
print("Projected vacation fund:", projected_fund)
print("Monthly savings needed:", monthly_needed)
print("Monthly shortfall/surplus:", monthly_shortfall)
print("Total shortfall/surplus at vacation:", total_shortfall)