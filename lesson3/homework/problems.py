# Problem 1
# Ask user for two test scores.
# If BOTH scores are at least 50, print "You passed both!"
# Otherwise, print "You failed at least one."

score1 = int(input("Please enter a test score: "))
score2 = int(input("Please enter another test score: "))
if score1 > 50 and score2 > 50:
    print("You passed both!")
else:
    print("You failed at least one test")

# Problem 2
# Ask user if they brought lunch and water (yes/no).
# If they brought lunch OR water, print "You're somewhat ready."
# If they brought both, print "You're fully ready!"
# If they brought neither, print "You're not ready."

lunch = input("Did you bring lunch? (yes/no) ")
water = input("Did you bring water?  (yes/no)")
if lunch == water == "yes":
    print("You're fully ready!")
elif (lunch == "no" and "yes" == water) or (lunch == "yes" and "no" == water):
    print("You're somewhat ready.")
else:
    print("You're not ready.")

# Problem 3
# Ask user to enter a number.
# If the number is NOT between 1 and 10 (inclusive), print "Out of range."
# Otherwise, print "In range."

number = int(input("Please enter a number: "))
if 0 < number < 11:
    print("In range.")
else:
    print("Out of range")

# Problem 4
# Ask the user for a test score (0-100).
# Print the grade based on score:
#   90 and above: "A"
#   80 to 89: "B"
#   70 to 79: "C"
#   60 to 69: "D"
#   below 60: "F"

test_score = int(input("Please enter a test score between 0 and 100: "))
if test_score > 90:
    print("A")
elif test_score > 80:
    print("B")
elif test_score > 70:
    print("C")
elif test_score > 60:
    print("D")
elif test_score < 60:
    print("F")

# Problem 5
# Ask the user for two numbers.
# If one is divisible by 5 AND the other is NOT divisible by 2, print "Interesting pair!"
# Otherwise, print "Plain pair."

number1 = int(input("Please enter a number: "))
number2 = int(input("Please enter another number: "))
if (number1 % 5 == 0 and number2 % 2 != 0) or (number2 % 5 == 0 and number1 % 2 != 0):
    print("Interesting pair!")
else:
    print("Plain pair.")