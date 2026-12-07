age = int(input())
ticket = int(input())

if(age<12):
  discount = 0.5
elif(age<=25):
  discount = 0.2
elif(age<=59):
  discount = 0.0
else:
  discount = 0.3
  
discount_amount = ticket * discount

final_ticket_price = ticket - discount_amount

print(f"Discount: Rs. {discount_amount:.1f}")
print(f"Final Ticket Price: Rs. {final_ticket_price :.1f}")