# if we store single value in single variable -->primitive data type
# if we store multiple values in single variable -->non-primitive data type
# list,tuple,sets,dictionaries

# revenue=int(input("enter the revenue:"))
# expenses=int(input("enter the expenses:"))

# if revenue>expenses:
#    profit=revenue-expenses
#    print(f"company is in profits of {profit}") 
# else:
#    loss=expenses-revenue
#    print(f"company is in loss of {loss}")

company_names=["RGF-MADHAPUR","RGF-KPHB","RGF-JUBLIEEHILLS"]

employees_count=[35,40,50]

ratings=[4.2,3.9,4.5]

company_active= [True,True,False]

# 1.add ameerpet branch 
# 2. add employees count for ameerpet branch

new_branch="RGF AMEERPET"

company_names.append(new_branch)
print(company_names)

emp_count=55
employees_count.append(emp_count)
print(employees_count)

rating=5.5
ratings.append(rating)
print(rating)