s=int(input("Total Numbers Of Tenants in the house: "))
if s>0:
    
    house_rent=float(input("enter the house rent of the month: "))
    food_ordered=float(input("enter the amount which you have spent on the food and snacking in a month: "))
    electricity_unit=float(input("Enter the electricity unit spent this month: "))
    electricity_charges=float(input("Enter the charge per unit: "))
    electricity_bill=electricity_charges*electricity_unit
    maid_expenses=float(input("Enter the salary of the maid per month: "))
    total=house_rent+food_ordered+electricity_bill+maid_expenses
    print("The total expenses of the month comes out be",total)
    per_head_expenses=total/s
    print("the total expenses in a month per head comes out to be:",per_head_expenses)
    
else:
    print("invalid input")

