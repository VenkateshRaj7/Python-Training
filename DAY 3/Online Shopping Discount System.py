purchase_amount=float(input())

if(purchase_amount > 10000):
  discount = 0.20
elif(purchase_amount >= 5000):
  discount = 0.10
elif(purchase_amount >= 2000):
  discount = 0.05
else:
  discount = 0.0
  
discount_amount = purchase_amount * discount

final_bill = purchase_amount - discount_amount

print(f"Discount Amount: {discount_amount:.2f}")
print(f"Final Bill: {final_bill:.2f}")

