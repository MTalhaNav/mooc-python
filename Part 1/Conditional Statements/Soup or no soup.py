name = str(input("Please tell me your name: "))
if name == "Jerry":
    print("Next please!")
if name != "Jerry":
    prt = int(input("How many portions of soup? "))
    print(f"The total cost is {prt * 5.90}")
    print("Next please!")