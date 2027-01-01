import time

DATA_FILE = 'budgetData.txt'
options_text = """Choose Option
1. View Budget
2. View Current Plan
3. Change Budget
4. Add Expense
5. Edit Expense
6. Clear Data
7. Exit"""

def load_file():
    data = {}
    try:
        read_file(data)
    except FileNotFoundError:
        print("❌ File not found")
        print("Creating file...")
        time.sleep(.6)
        with open(DATA_FILE, "w"):
            read_file(data)
        print("✅ File created!")
    return data

def read_file(data):
    with open(DATA_FILE, "r") as f:
            try:
                for line in f:
                    name, amount = line.strip().split(",")
                    data[name] = amount
            except ValueError:
                pass

def save_data(data):
    print("Saving...")
    with open(DATA_FILE, "w") as f:
        for name, amount in data.items():
            f.writelines(f"{name},{amount}\n")
    time.sleep(.6)
    print("💵 Saved! ✅")

def view_budget(data):
    try:
        print(f"Weekly budget is: ${data['budget']} 💵")
        print(f"Monthly budget is: ${float(data['budget']) * 4} 💵")
        print(f"Yearly budget is: ${float(data['budget']) * 52} 💵")
    except KeyError:
        print("❌ No budget found, add one!")
        time.sleep(.3)

def view_current_plan(data):
    budget = 0
    total = 0
    savings = 0
    for name, amount in data.items():
        if name == "budget":
            budget = float(amount)
            print(f"Weekly Budget: ${amount}")
        else:
            print(f"{name}: ${amount}")
            total += float(amount)
    savings = budget - total
    print(f"Total expenses are: ${total}")
    print(f"Savings are: ${savings}")
    if savings < 0:
        print("⚠️ You're in debt!!! ⚠️")

def change_budget():
    while True:
        try:
            new_budget = float(input("New weekly budget: $"))
            break
        except ValueError:
            print("❌ Please enter a number. 🙄")
            time.sleep(.3)
    print(f"✅ Successfully changed weekly budget to {new_budget}.")
    return new_budget

def add_expense(data):
    while True:
        new_expense_name = input("Name of new expense: ")
        if new_expense_name in ("budget", "total", "savings"):
            print("❌ Please name that something else.")
            time.sleep(.3)
        elif new_expense_name in data:
            print("❌ Expense already exists, try another name.")
            time.sleep(.3)
        else:
            break
    while True:
        try:
            new_expense_cost = float(input("Cost: $"))
            break
        except ValueError:
            print("❌ Please enter a number. 🙄")
            time.sleep(.3)
    print(f"✅ Added {new_expense_name} for ${new_expense_cost} to budget tracker.")
    return new_expense_name, new_expense_cost

def edit_expense(data):
    print("How would you like to modify expenses?\n1. Remove Expense\n2. Change expense cost")
    while True:
        subOption = input("Option: ")
        if subOption == "1":
            while True:
                expense = input("Choose an expense to remove: ")
                try:
                    data.pop(expense)
                    print(f"✅ Expense '{expense}' successfully removed!")
                    break
                except KeyError:
                    print("❌ Expense doesn't exist, try again.")
                    time.sleep(.3)
            break
        
        elif subOption == "2":
            while True:
                try:
                    expense = input("Choose an expense to edit: ")
                    if not expense in data:
                        raise KeyError
                    while True:
                        try:
                            newExpenseCost = float(input("New cost: $"))
                            break
                        except ValueError:
                            print("❌ Please enter a number.")
                            time.sleep(.3)
                    data[expense] = newExpenseCost
                    print(f"✅ Cost for {expense} changed to {newExpenseCost}.")
                    break
                except KeyError:
                    print("❌ Expense doesn't exist, try again.")
                    time.sleep(.3)
            break
        
        else:
            print("❌ Invalid choice, try again.")
            time.sleep(.3)
    return data





def main():
    data = load_file()
    while True:
        print(options_text)
        option = input("Option: ").strip()
        match option:
            case "1":
                view_budget(data)
            case "2":
                view_current_plan(data)
            case "3":
                data["budget"] = change_budget()
            case "4":
                new_expense_name, new_expense_cost = add_expense(data)
                data[new_expense_name] = new_expense_cost
            case "5":
                data = edit_expense(data)
            case "6":
                data.clear()
                print("✅ Data cleared!")
            case "7":
                save_data(data)
                break
            case _:
                print("❌ Invalid choice, try again.")





if __name__ == "__main__":
    main()