Balance=5000
print("-------ATM MENU-------")
print("1. chech balance")
print("2.Deposit amount")
print("3.Withdraw amount")
print("4.exit")
choice=int(input("enter your choice: "))
if choice == 1:
    print("your balance is: ")
    print(Balance)
elif choice == 2:
    amount=float(input("enter the amount to deposit: "))
    total_balance=Balance+amount
    print("your balance is: ", total_balance)
    print(total_balance)
elif choice == 3:
    amount = float(input("enter the amount for withdraw: "))
    if amount>Balance:
        print("insufficient balance")
    else:
        Balance-amount
        print("your balance is: ",Balance)
elif choice == 4:
    print("exit")
    print("thank you for using atm")
else:
    print("invalid choice")
