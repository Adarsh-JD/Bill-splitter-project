def bill_splitter():
    print("💰 Welcome to the Bill Splitter / Expense Calculator 💰\n")

    while True:  # keeps running until you break it
        # Get inputs
        total_bill = float(input("Enter the total bill amount (₹): "))
        people = int(input("Enter the number of people: "))
        tip_percent = float(input("Enter tip percentage (for example, 10 for 10%): "))

        # Calculations
        tip_amount = (tip_percent / 100) * total_bill
        total_with_tip = total_bill + tip_amount
        share = total_with_tip / people

        # Display results
        print("\n------------------------------")
        print(f"Total Bill: ₹{total_bill:.2f}")
        print(f"Tip ({tip_percent}%): ₹{tip_amount:.2f}")
        print(f"Total with Tip: ₹{total_with_tip:.2f}")
        print(f"Each person should pay: ₹{share:.2f}")
        print("------------------------------\n")

        # Ask if user wants to continue
        again = input("Do you want to calculate another bill? (yes/no): ").lower()
        if again != "yes":
            print("\n🎉 Thanks for using the Bill Splitter! 🎉")
            break  # exit the while loop

# Run the program
bill_splitter()
