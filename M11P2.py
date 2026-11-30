def calcAverage(totalPoints):
    average = totalPoints / 3
    
    return average

def calcTotal(score1, score2, score3):
    totalPoints = score1 + score2 + score3
    
    return totalPoints

# Main
print("Enter student's last name:")
lastName = input()
print("Enter exam score 1:")
score1 = float(input())
print("Enter exam score 2:")
score2 = float(input())
print("Enter exam score 3:")
score3 = float(input())
totalPoints = calcTotal(score1, score2, score3)
average = calcAverage(totalPoints)
print("Last Name: " + lastName)
print("Total Points: " + str(totalPoints))
print("Average: " + str(average))
