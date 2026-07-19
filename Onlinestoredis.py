purchase = float(input("Enter total purchase amount (NPR): "))
member = input("Are you a loyalty member? (yes/no): ").lower()

discount = 0
#  Discount based on purchase amount
if purchase < 1000:
    discount = 0

elif purchase < 5000:
    discount = 5

elif purchase < 15000:
    discount = 10

else:
    discount = 20

discounted_price = purchase - (purchase * discount / 100)

# Loyalty members extra discount
if member == "yes":
    discounted_price -= discounted_price * 0.05

print(f"Final payable amount: NPR {discounted_price:.2f}")