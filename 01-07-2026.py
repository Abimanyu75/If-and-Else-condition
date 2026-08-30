amount=int(input("Enter the amount"))
coupon=input("yes or no").lower()=="yes"

a= (amount >=1000)
b= (coupon)
if a and b:
    print ("You are eligible for discount")
     
else:
     print("Not eligible")
