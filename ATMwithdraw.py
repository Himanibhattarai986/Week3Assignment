Account_balance = int(input("Enter your current account balance: "))
daily_withdrawn_amount = int(input("Enter the amount already withdrawn today: "))
withdrawal_amount = int(input("Enter the amount you want to withdraw: "))

if withdrawal_amount % 500 !=0:
    print("Invalid withdrawal amount. Please enter a multiple of NPR 500.")

elif withdrawal_amount > Account_balance:
    print("Insufficient balance. Please enter a valid amount.")

elif daily_withdrawn_amount + withdrawal_amount > 50000:
    print("Daily withdrawal limit reached.")
    
else:
    Account_balance = Account_balance - withdrawal_amount
    print("Withdrawal successful.")
    print("Your current balance after withdrawal: NPR", Account_balance)