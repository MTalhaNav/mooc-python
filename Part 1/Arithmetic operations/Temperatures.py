# Write your solution here
Far = int(input("Please type in a temperature (F): "))
cel = (Far - 32) * 5 / 9
print(f"{Far} degrees Fahrenheit equals {cel} degrees Celsius")
if cel < 0:
    print("Brr! It's cold in here!")