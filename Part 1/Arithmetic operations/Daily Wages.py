# Write your solution here
hrly = float(input("Hourly wage: "))
hrw = float(input("Hours worked: "))
day = str(input("Day of the week: "))
if day != "Sunday":
    print(f"Daily wages: {hrly * hrw} euros")
if day == "Sunday":
    wage = 2 * (hrly * hrw)
    print(f"Daily wages: {wage} euros")