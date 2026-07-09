def bank_menu():
    print("Welcome to ApnaKatha Bank")

    current_user = None  # track logged-in customer

    while True:
        print("\n========== MENU ==========")
        print("1. Create Account")
        print("2. Login")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Balance Check")
        print("6. Logout")
        print("7. Exit")
        print("8. List All Accounts")
        print("9. Transaction History")

        choice_input = input("Enter your choice: ").strip()
        if choice_input.lower() in ["exit", "quit", "7"]:
            choice = 7
        else:
            try:
                choice = int(choice_input)
            except ValueError:
                print("Invalid input. Please enter a number between 1–9.")
                continue

        # CREATE ACCOUNT
        if choice == 1:
            name = input("Enter customer name: ").strip()
            try:
                amount = int(input("Enter initial deposit: ").strip())
            except ValueError:
                print("Invalid amount.")
                continue

            found = False
            try:
                with open("register.txt", "r") as file:
                    customers = file.readlines()
                for customer in customers:
                    parts = customer.strip().split(",")
                    if len(parts) == 2:
                        customer_name, _ = parts
                        if customer_name.lower().strip() == name.lower():
                            found = True
                            break
            except FileNotFoundError:
                pass

            if found:
                print("Customer already exists!")
            else:
                with open("register.txt", "a") as file:
                    file.write(f"{name},{amount}\n")
                print("Account created successfully.")

        # LOGIN
        elif choice == 2:
            name = input("Enter customer name: ").strip()
            try:
                with open("register.txt", "r") as file:
                    customers = file.readlines()
                current_user = None
                for customer in customers:
                    parts = customer.strip().split(",")
                    if len(parts) == 2:
                        customer_name, _ = parts
                        if customer_name.lower().strip() == name.lower():
                            current_user = customer_name
                            print(f"Logged in as {current_user}")
                            break
                if current_user is None:
                    print("Customer not found.")
            except FileNotFoundError:
                print("No accounts found.")

        # DEPOSIT
        elif choice == 3:
            if not current_user:
                print("Please login first.")
                continue
            try:
                deposit = int(input("Enter deposit amount: ").strip())
            except ValueError:
                print("Invalid amount.")
                continue

            try:
                with open("register.txt", "r") as file:
                    customers = file.readlines()
                updated_data = []
                for customer in customers:
                    parts = customer.strip().split(",")
                    if len(parts) != 2:
                        updated_data.append(customer)
                        continue
                    customer_name, amount = parts
                    amount = int(amount)
                    if customer_name.lower().strip() == current_user.lower().strip():
                        amount += deposit
                        print("Amount deposited successfully.")
                        # log transaction
                        with open("transactions.txt", "a") as tfile:
                            tfile.write(f"{current_user} deposited {deposit}\n")
                    updated_data.append(f"{customer_name},{amount}\n")
                with open("register.txt", "w") as file:
                    file.writelines(updated_data)
            except FileNotFoundError:
                print("No accounts found.")

        # WITHDRAW
        elif choice == 4:
            if not current_user:
                print("Please login first.")
                continue
            try:
                withdraw = int(input("Enter withdrawal amount: ").strip())
            except ValueError:
                print("Invalid amount.")
                continue

            try:
                with open("register.txt", "r") as file:
                    customers = file.readlines()
                updated_data = []
                for customer in customers:
                    parts = customer.strip().split(",")
                    if len(parts) != 2:
                        updated_data.append(customer)
                        continue
                    customer_name, amount = parts
                    amount = int(amount)
                    if customer_name.lower().strip() == current_user.lower().strip():
                        if withdraw <= amount:
                            amount -= withdraw
                            print("Withdrawal successful.")
                            # log transaction
                            with open("transactions.txt", "a") as tfile:
                                tfile.write(f"{current_user} withdraw {withdraw}\n")
                        else:
                            print("Insufficient balance.")
                    updated_data.append(f"{customer_name},{amount}\n")
                with open("register.txt", "w") as file:
                    file.writelines(updated_data)
            except FileNotFoundError:
                print("No accounts found.")

        # BALANCE CHECK
        elif choice == 5:
            if not current_user:
                print("Please login first.")
                continue
            try:
                with open("register.txt", "r") as file:
                    customers = file.readlines()
                found = False
                for customer in customers:
                    parts = customer.strip().split(",")
                    if len(parts) == 2:
                        customer_name, amount = parts
                        if customer_name.lower().strip() == current_user.lower().strip():
                            print(f"Balance check complete. Current Balance for {current_user}: {amount}")
                            found = True
                            break
                if not found:
                    print("Customer not found in file.")
            except FileNotFoundError:
                print("No accounts found.")

        # LOGOUT
        elif choice == 6:
            if current_user:
                print(f"Logged out from {current_user}")
                current_user = None
            else:
                print("No user is logged in.")

        # EXIT
        elif choice == 7:
            print("Thank you for using ApnaKatha Bank.")
            break

        # LIST ALL ACCOUNTS
        elif choice == 8:
            try:
                with open("register.txt", "r") as file:
                    customers = file.readlines()
                if not customers:
                    print("No accounts found.")
                else:
                    print("\n--- All Accounts ---")
                    for customer in customers:
                        parts = customer.strip().split(",")
                        if len(parts) == 2:
                            print(f"Name: {parts[0]}, Balance: {parts[1]}")
            except FileNotFoundError:
                print("No accounts found.")

        # TRANSACTION HISTORY
        elif choice == 9:
            if not current_user:
                print("Please login first.")
                continue
            try:
                with open("transactions.txt", "r") as tfile:
                    lines = tfile.readlines()
                print(f"\n--- Transaction History for {current_user} ---")
                found = False
                for line in lines:
                    if line.startswith(current_user):
                        print(line.strip())
                        found = True
                if not found:
                    print("No transactions yet.")
            except FileNotFoundError:
                print("No transactions recorded.")

        else:
            print(f"Invalid choice '{choice}'. Please enter 1–9.")


bank_menu()
