def calcCommission(sales):
    if sales > 100000:
        commission = sales * 0.1
    else:
        commission = sales * 0.05
    
    return commission

def calcTarget(sales):
    target = sales * 0.05
    
    return target

# Main
print("Enter salesperson last name:")
lastName = input()
print("Enter sales")
sales = float(input())
commission = calcCommission(sales)
target = calcTarget(sales)
print("Salesperson: " + lastName)
print("Commission: $" + str(commission))
print("Next Year's Target: $" + str(target))
