power=float(input("enter a power consumed :"))
if power<=100:
    bill=power*5
    print(f"total bill =₹{bill}")
elif power<=200:
    bill=power*7
    print(f"total bill =₹{bill}")
else:
    bill=power*10
    print(f"total bill =₹{bill}")
    
