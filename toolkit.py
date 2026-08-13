# Personal Mini-Toolkit

shopping_list = []

while True:
    print("\n=== PERSONAL MINI-TOOLKIT ===")
    print("1. Age Checker")
    print("2. Countdown")
    print("3. Shopping List")
    print("4. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        age = int(input("Enter your age: "))

        if age >= 18:
            print("You are an adult.")
        else:
            print("You are a child.")

    elif choice == "2":
        number = int(input("Enter a starting number: "))

        while number > 0:
            print(number)
            number -= 1

        print("Blast off!")

    elif choice == "3":
        item = input("Enter an item to add: ")
        shopping_list.append(item)

        print("\nShopping List:")

        for item in shopping_list:
            print("-", item)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")