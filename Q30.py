units = int(input("Enter units consumed: "))
if units <= 200:
    if units <= 100:
        bill = units * 3
    else:
        bill = 100 * 3 + (units - 100) * 4
else:
    if units <= 300:
        bill = 100 * 3 + 100 * 4 + (units - 200) * 5
    else:
        bill = 100 * 3 + 100 * 4 + 100 * 5 + (units - 300) * 6
print("Total bill: Rs.", bill)