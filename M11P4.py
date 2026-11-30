def calcAverage(score1, score2, score3):
    average = score1 + score2 + score3 / 3
    
    return average

def calcHandicapAverage(average, handicap):
    handicapAverage = average + handicap
    
    return handicapAverage

# Main
print("Enter bowler's last name:")
lastName = input()
print("Enter game score 1:")
score1 = float(input())
print("Enter game score 2:")
score2 = float(input())
print("Enter game score 3:")
score3 = float(input())
print("Enter handicap:")
handicap = float(input())
average = calcAverage(score1, score2, score3)
handicapAverage = calcHandicapAverage(average, handicap)
print("Last Name: " + lastName)
print("Average Score: " + str(average))
print("Average Score With Handicap: " + str(handicapAverage))
