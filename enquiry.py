user=input("enter username")
for u in VJB.values():
	if u["username"]==user:
		print("balance enquiry")
		print("username:",u["username"])
		print("Account Number:",u["acc_number"])
		print("balance:",u["balance"])
		break
else:
	print("username does not found")
