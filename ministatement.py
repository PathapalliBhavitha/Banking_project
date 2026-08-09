user=input("Enter username:")
for u in VJB.values():
if u["username"]==user:
user=True
print("----Mini Statement----")
print("Name:",u["name"])
print("Account Number:",u["acc_number"])
print("Username:",u["username"])
print("Email:",u["email"])
print("Current Balance:",u["balance"])
break
if not user:
print("Username is  not found")