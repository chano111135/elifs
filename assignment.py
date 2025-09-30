print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 93 or above")
print("  A-: 90 or above")
print("  B+: 87 or above")
print("  B: 83 or above")
print("  B-: 80 or above")
print("  C+: 77 or above")
print("  C: 73 or above")
print("  C-: 70 or above")
print("  D+: 67 or above")
print("  D: 63 or above")
print("  D-: 60 or above")
print("  F:  well its the only left hint hint else")
print()

grade = 88
if grade >= 93:
    print("grade: A")
elif grade >= 90:
    print("grade: A-")
elif grade >= 87:
    print("grade: B+")
elif grade >= 83:
    print("grade: B")
elif grade >= 80:
    print("grade: B-")
elif grade >= 77:
    print("grade: C+")
elif grade >= 73:
    print("grade: C")
elif grade >= 70:
    print("grade: C-")
elif grade >= 67:
    print("grade: D+")
elif grade >= 63:
    print("grade: D")
elif grade >= 60:
    print("grade: D-")
else:
    print("grade: F")

# do not use nesting.  use if/elif/else


print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature = 75
is_raining = false
is_snowing = false

if temperature > 75 and not is_raining:
    advice = "Wear shorts and a t-shirt!"
elif temperature <= 32 or is_snowing:
    advice = "Wear a heavy coat and boots!"
else:
    advice = "Dress comfortably!"

# do not use nesting.  use if/elif/else











































if score >= 93:
    grade = "A"
elif score >= 90:
    grade = "A-"
elif score >= 87:
    grade = "B+"
elif score >= 83:
    grade = "B"
elif score >= 80:
    grade = "B-"
elif score >= 77:
    grade = "C+"
elif score >= 73:
    grade = "C"
elif score >= 70:
    grade = "C-"
elif score >= 67:
    grade = "D+"
elif score >= 63:
    grade = "D"
elif score >= 60:
    grade = "D-"
else:
    grade = "F"
print(f"The letter grade is: {grade}")
# CHALLENGE 1: GRADE CALCULATOR
print("CHALLENGE 1: GRADE CALCULATOR")
print("*" * 48)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print(" A: 93 or above")
print(" A-: 90 or above")
print(" B+: 87 or above")
print(" B: 83 or above")
print(" B-: 80 or above")
print(" C+: 77 or above")
print(" C: 73 or above")
print(" C-: 70 or above")
print(" D+: 67 or above")
print(" D: 63 or above")
print(" D-: 60 or above")
print(" F: well its the only left hint hint else")
print()

# do not use nesting. use if/elif/else

score = int(input("Enter the numerical score: "))

if score >= 93:
    grade = "A"
elif score >= 90:
    grade = "A-"
elif score >= 87:
    grade = "B+"
elif score >= 83:
    grade = "B"
elif score >= 80:
    grade = "B-"
elif score >= 77:
    grade = "C+"
elif score >= 73:
    grade = "C"
elif score >= 70:
    grade = "C-"
elif score >= 67:
    grade = "D+"
elif score >= 63:
    grade = "D"
elif score >= 60:
    grade = "D-"
else:
    grade = "F"

print(f"The letter grade is: {grade}")
print()