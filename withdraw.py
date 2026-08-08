user = input("Enter username:")
amount = int(input("Enter amount:"))

for u in VJB.values():
        if u["username"] == user:
            choice = input("Deposit or withdraw(D/W):").upper()
            if amount<2000:
                print("Minimum amount is 2000")
        elif choice == "D":
            u["balance"] += amount
            print("Deposited:", amount)
            print("New Balance:", u["balance"])
        elif choice == "W" and amount <=["balance"]:
            u["balance"] -= amount
            print("Withdrawn:", amount)
            print("Remaining Balance:", u["balance"])
        elif choice == "W":
            print("Insufficient balance")
        else:
            print("Invalid choice")
        break
else:
   print("Invalid username")
 