print("I hope you are happy my girl")
total_salary=float(input("enter your total salaary here:")) #total salary
#enter rent of flat
rent=float(input("Enter your flat rent:"))
#enter your grosery
grosery=float(input("Enter your grosery bill:"))
#enter your electricity bill
electricity_bill=float(input("Enter your electricity bill :"))
#for health
health_expences=float(input("Enter your health expences:"))
#for skin
skin_expences=float(input("Enter your skin expences:"))
#money reserved for shopping
shopping=float(input("Enter your money reserved for shopping:"))
#donation
donation=float(input("Enter money you want to donate:"))


#total expences
total_expences=rent+grosery+health_expences+skin_expences+shopping+donation+ electricity_bill

print("your total_expences =",total_expences)

remaining_salary=total_salary-total_expences
print("total remaining_salary=",remaining_salary)

print("Have a nice day!")
