import time

import budgetPlannerModules as functions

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





def main():
    data = load_file()
    while True:
        print(options_text)
        option = input("Option: ").strip()
        match option:
            case "1":
                functions.view_budget(data)
            case "2":
                functions.view_current_plan(data)
            case "3":
                data["budget"] = functions.change_budget()
            case "4":
                new_expense_name, new_expense_cost = functions.add_expense(data)
                data[new_expense_name] = new_expense_cost
            case "5":
                data = functions.edit_expense(data)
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