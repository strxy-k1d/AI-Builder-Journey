def calculator():
    while True:
        print("\n===============================")
        print("Welcome to the Smart Calculator!")
        print("===============================")

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = input("Enter your choice (1-4): ")

        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        if choice == '1':
            print("Addition Result:", num1 + num2)
        elif choice == '2':
            print("Subtraction Result:", num1 - num2)
        elif choice == '3':
            print("Multiplication Result:", num1 * num2)
        elif choice == '4':
            if num2 == 0:
                print("Cannot divide by zero")
            else:
                print("Division Result:", num1 / num2)
        else:
            print("Invalid choice")

        # ✅ Input validation loop
        while True:
            again = input("Do you want to perform another calculation? (yes/no): ").lower()

            if again == 'yes':
                break
            elif again == 'no':
                print("Thanks for using Smart Calculator 👋")
                return
            else:
                print("Invalid input! Please type 'yes' or 'no'.")

calculator()
