import sys
name = input("Please enter your name: ")
area = input("Please Enter your area: ")
phone = input("Enter your mobile number 11 digits only: ")
phone = phone.replace("-","")
if len(phone)==11:
      True
else:
    print("Please enter valid phone no")
    phone = input("Enter your mobile number 11 digits only: ")
    sys.exit()
hours = input("Enter hours you need: ")

print("1. AC service 1000 additional 800 per hour")
print("2. Carpenter 1200 additional 800 per hour")
print("3. Electretion 1500 additional 900 per hour")

choise = int(input("Please enter you need: "))

if choise==1:
    if hours == 1:
        total_charges = 1000
    else:
        total_charges = 1800

elif choise ==2 :
    if hours == 1:
            total_charges = 1200
    else:
            total_charges = 2000

elif choise ==3 :
    if hours == 1:
            total_charges = 1500
    else:
            total_charges = 2400

else :
      print("invalid choise")
      sys.exit()
    
print("="*40)
print(f"Thank you for order {name} ")
print(f"Our Reresentative will arrive to {area} ")
print(f"Your contact no is {phone} ")
print(f"Your total Bill payable is:{total_charges:,} ")
print("="*40)
