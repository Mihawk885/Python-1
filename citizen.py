while True:
    age = int(input("Enter your age: "))
    ctzn = input("Are you a citizen? (yes/no): ").lower()

    if ctzn == "yes":
        citizen = True
    elif ctzn == "no":
        citizen = False
    else:
        print("Invalid input! Please type yes or no.\n")
        continue

    if age >= 18 and citizen:
        print("You are eligible for 10% Discount.\n")
    else:
        print("Sorry, not eligible.\n")

  
    choice = input("Do you want to continue? (yes/no): ").lower()

    if choice == "no":
        print("Program stopped.")
        break 