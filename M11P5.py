def calcAdjustedIncome(grossIncome, dependents):
    adjustedIncome = grossIncome - dependents * 12000
    
    return adjustedIncome

def calcTax(adjustedIncome):
    if adjustedIncome > 50000:
        incomeTax = adjustedIncome * 0.2
    else:
        incomeTax = adjustedIncome * 0.1
    if incomeTax < 0:
        incomeTax = 100
    
    return incomeTax

# Main
print("Enter last name:")
lastName = input()
print("Enter number of dependents:")
dependents = int(input())
print("Enter gross income:")
grossIncome = float(input())
adjustedIncome = calcAdjustedIncome(grossIncome, dependents)
incomeTax = calcTax(adjustedIncome)
print("Last Name: " + lastName)
print("Gross Income: $" + str(grossIncome))
print("Adjusted Gross Income: $" + str(adjustedIncome))
print("Income Tax: $" + str(incomeTax))
