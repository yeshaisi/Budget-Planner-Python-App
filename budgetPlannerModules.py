import time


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
        print("⚠️ You're in debt! Spend less! ⚠️")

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