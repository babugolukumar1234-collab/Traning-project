'''WAP to input the number of electicity unit consumed and calculate the bill using below rate chart,
fist 100 units : 2 per unit
next 100 units : 3 per unit 
remaining units : 5 per unit'''

# euc = int(input("electricity unit consume:"))
# fist_100unit = 100 * 2
# second_100unit = 100 * 3
# last_unit = (euc -200) * 5
# total_electic_bill = fist_100unit+ second_100unit+last_unit
# print("electricity consume",euc)
# print("fist 100 unit",fist_100unit)
# print("second 100 unit",second_100unit)
# print("remain unit",last_unit)
# print("total electic bill",total_electic_bill)


units  = int(input("enter the number of units consumed:"))
bill = 0

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = 100 * 2 +(units - 100)*3
else :
    bill = 100 *2 + 100*3 +(units - 200)*5
print(f"the total bill is : rs.{bill}")


print("improve your coding")
print("a little im[pproving your coding]")