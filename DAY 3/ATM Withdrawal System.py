balance=float(input())
withdrawal_amount =int(input())
if(withdrawal_amount<=0):
  print("Invalid withdrawal amount")
elif(withdrawal_amount % 100 != 0):
  print("Withdrawal amount must be a multiple of 100")
elif(withdrawal_amount > balance):
  print("Insufficient balance")
elif(balance - withdrawal_amount< 1000):
  print("Minimum balance of Rs. 1000 must be maintained")
else:
  print(f"Remaining Balance: {balance - withdrawal_amount:.0f}")