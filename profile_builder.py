# Profile Builder

# 1. Ask for 5 inputs
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
hobby = input("Enter your favorite hobby: ")

# 2. Create full_name variable using + operator
full_name = first_name + " " + last_name

# 3. Display the profile card
print("----------------------------------")
print("          STUDENT PROFILE         ")
print("----------------------------------")

# Using comma separation
print("Full Name:", full_name)

# Using string concatenation (+) - Note: age is a string from input()
print("Age: " + age + " years old")

print("Location:", city)

print("Hobby:", hobby)

# Using both comma and concatenation in one line
print("Welcome to Masai School,", first_name + " " + last_name + "!")

print("----------------------------------")
print("        END OF PROFILE            ")

