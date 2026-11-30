def calculateDiscount(quantity, price, discountRate, discountAmount, discountedPrice):
    discountAmount = quantity * price * discountRate
    discountedPrice = quantity * price - discountAmount

# Main
print("Enter quantity: ")
quantity = int(input())
print("Enter price: ")
price = float(input())
print("Enter discount rate as a decimal: ")
discountRate = float(input())
discountAmount = 0
discountedPrice = 0
calculateDiscount(quantity, price, discountRate, discountAmount, discountedPrice)
print("Quantity: " + str(quantity))
print("Price: $" + str(price))
print("Discount Amount: $" + str(discountAmount))
print("Discounted Price: $" + str(discountedPrice))
