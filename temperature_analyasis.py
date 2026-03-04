# Name: Shashank Kumbhare
# Roll Number: iitp_aimlm_2601067
# Assignment: Python Loops & Automation - Subjective Question
#Weekly Temperature Analysis

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]

# Initialize with the first element
highest = temperatures[0]
lowest = temperatures[0]

for temp in temperatures:
    if temp > highest:
        highest = temp
    if temp < lowest:
        lowest = temp


print(f"Highest Temperature:",highest,"°C")
print(f"Lowest Temperature:",lowest,"°C")


print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]

hot_days = 0
for temp in temperatures:
    if temp <= 30:
        continue  # skip non-hot days
    hot_days += 1

print(f"Hot Days (>30°C):",hot_days)


print("\n===== Task 3: Alert System =====")

temperatures = [28, 32, 35, 40, 31, 33, 30]

hot_days_before_alert = 0
day_counter = 0

for temp in temperatures:
    day_counter += 1
    if temp >= 40:
        print(f"Hot Days before alert:", hot_days_before_alert)
        print(f"Alert! Extreme temperature", temp, "°C detected on Day", day_counter)
        break

    if temp > 30:
        hot_days_before_alert +=1