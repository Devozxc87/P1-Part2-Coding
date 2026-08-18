name = input("Enter Name: ")
number = input("Enter Contact Number: ")
address = input("Enter Address: ")

item1 = input("Enter Product: ")
price1 = float(input("Enter Price: "))
quantity1 = int(input("Enter Quantity: "))

item2 = input("Enter Product: ")
price2 = float(input("Enter Price: "))
quantity2 = int(input("Enter Quantity: "))

item3 = input("Enter Product: ")
price3 = float(input("Enter Price: "))
quantity3 = int(input("Enter Quantity: "))

amount1 = price1 * quantity1
amount2 = price2 * quantity2
amount3 = price3 * quantity3


discount = float(input("Enter Discount (%): "))
subtotal = amount1 + amount2 + amount3
discount = subtotal * (discount / 100)
totalamount = subtotal - discount

print("==============================")
print("STORE RECEIPT")
print("==============================")


print("Customer Name :", name )
print("Contact No. :", number)
print("Address    :", address)


print("-------------------------")

print("Product     Price  Qty  Amount")

print("-------------------------")

print(item1,     price1,  quantity1,  amount1)
print(item2,     price2,  quantity2, amount2)
print(item3,     price3,  quantity3,  amount3)

print("-------------------------")



print("Subtotal",          subtotal)
print("Discount (%)",    discount)

print("-------------------------")

print("TOTAL",            totalamount)

print("==============================")


print("Thank you for your purchase!")
print("Please come again!")
