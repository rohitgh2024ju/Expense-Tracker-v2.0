# -------- IMPORTS --------
import os
import json
from datetime import datetime


# -------- Expense CLASS --------


class Expense:
    def __init__(self, date, category, value, note):
        self.date = str(date)
        self.category = category
        self.value = int(value)
        self.note = note

    def save(self):
        data = {
            "date": self.date,
            "category": self.category,
            "value": self.value,
            "note": self.note,
        }
        if not os.path.exists("Expense_data.json"):
            with open("Expense_data.json", "w") as file:
                json.dump([data], file, indent=4)
        else:
            with open("Expense_data.json", "r") as file:
                content = json.load(file)
            content.append(data)
            with open("Expense_data.json", "w") as file:
                json.dump(content, file, indent=4)

        print("💾 Saved successfully!")


# -------- ExpenseTracker CLASS --------


class ExpenseTrack:
    def __init__(self, filename="Expense_data.json", budget=None):
        self.filename = filename
        self.budget = budget

    def display(self):
        if not os.path.exists("Expense_data.json"):
            print("⚠ No data found!")
            return []

        with open("Expense_data.json", "r") as file:
            content = json.load(file)

        print("\n------ All Expenses ------")
        for index, data in enumerate(content, start=1):
            print(f"{index}. {data}")
        print("--------------------------")

        return content

    def edit(self):
        content = self.display()
        if not content:
            return

        index = int(input("Enter index to edit: "))
        print("\nWhat do you want to edit?")
        for i, v in enumerate(["date", "category", "value", "note"], start=1):
            print(i, v)

        option = int(input("Select field number: "))

        if option == 1:
            content[index - 1]["date"] = input("New date: ")
        elif option == 2:
            content[index - 1]["category"] = input("New category: ")
        elif option == 3:
            content[index - 1]["value"] = int(input("New value: "))
        elif option == 4:
            content[index - 1]["note"] = input("New note: ")

        with open("Expense_data.json", "w") as file:
            json.dump(content, file, indent=4)

        print("✏ Edited successfully!")

    def delete(self):
        content = self.display()
        if not content:
            return

        index = int(input("Enter index to delete: "))
        content.pop(index - 1)

        with open("Expense_data.json", "w") as file:
            json.dump(content, file, indent=4)

        print("🗑 Deleted successfully!")

    def set_budget(self, value):
        self.budget = value
        print(f"🎯 Budget set to {value}")

    def load(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as file:
            return json.load(file)

    def total_spent(self):
        content = self.load()
        if not content:
            print("No expenses found.")
            return 0

        total = sum(x["value"] for x in content)
        print(f"💰 Total spent: {total}")

        if self.budget is not None:
            remaining = self.budget - total
            if remaining < 0:
                print(f"⚠ Budget exceeded by {-remaining}")
            else:
                print(f"✔ Remaining budget: {remaining}")

        return total

    def sort_by_value(self):
        data = sorted(self.load(), key=lambda x: x["value"])
        print("\n🔽 Sorted by Value:")
        for row in data:
            print(row)

    def sort_by_date(self):
        data = self.load()
        for item in data:
            item["date"] = datetime.strptime(item["date"], "%Y-%m-%d").date()
        data = sorted(data, key=lambda x: x["date"])
        print("\n📅 Sorted by Date:")
        for row in data:
            print(row)

    def max_expense(self):
        data = self.load()
        if not data:
            return print("No data.")
        print("🔥 Highest expense:", max(data, key=lambda x: x["value"]))

    def min_expense(self):
        data = self.load()
        if not data:
            return print("No data.")
        print("🧊 Lowest expense:", min(data, key=lambda x: x["value"]))


# -------- UI MENU --------

print("----- Welcome to Expense Tracker -----")
name = input("Please enter your name: ")
print(f"\nHello {name.title()}, let's manage your money wisely 💼")


tracker = ExpenseTrack()

while True:
    print("\n📌 MENU")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Show Total + Budget Status")
    print("6. Sort by Value")
    print("7. Sort by Date")
    print("8. Set Budget")
    print("9. Show Max Expense")
    print("10. Show Min Expense")
    print("11. Exit")

    choice = input("\nSelect option: ")

    if choice == "1":
        date = input("Date (YYYY-MM-DD): ")
        category = input("Category: ")
        value = input("Amount: ")
        note = input("Note: ")
        Expense(date, category, value, note).save()

    elif choice == "2":
        tracker.display()

    elif choice == "3":
        tracker.edit()

    elif choice == "4":
        tracker.delete()

    elif choice == "5":
        tracker.total_spent()

    elif choice == "6":
        tracker.sort_by_value()

    elif choice == "7":
        tracker.sort_by_date()

    elif choice == "8":
        tracker.set_budget(int(input("Enter budget amount: ")))

    elif choice == "9":
        tracker.max_expense()

    elif choice == "10":
        tracker.min_expense()

    elif choice == "11":
        print("👋 Goodbye!")
        break
