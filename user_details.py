name = input("Enter username: ")
u = next((u for u in VJB.values() if u["username"] == name), None)
if u:
    print(name, u["acc_number"], u["email"], "*" * len(u["password"]), u["balance"])
else:
    print("User not found")

for limit in [1000, 5000, 7000]:
    print(f"\nAbove ₹{limit}:")
    print([u["name"] for u in VJB.values() if int(u["balance"]) > limit])