from datetime import datetime
import os, json

# Record class
class Record:
    def __init__(self, id, type, date_time, category, amount, note=""):
        self.id=id
        self.type=type
        self.date_time=date_time
        self.category=category
        self.amount=amount
        self.note=note

    def info(self):
        return f"{self.id:<2} | {self.type:<8} | {self.date_time:<12} | {self.category:<15} | {self.amount:<8} | {self.note}"
    
    def to_dict(self):
        return {
            "id": self.id,
            "type": self.type,
            "date_time": self.date_time,
            "category": self.category,
            "amount": self.amount,
            "note": self.note
        }
    

# Variables
JSON_FILE = "records.json"

categories = {
    "income": ["Salary", "Bonus", "Side Hustle", "Freelance", "Investment", "Cashback", "Other"],
    "expense": ["Shopping", "Transport", "Medicine", "Groceries", "Utilities", "Entertainment", "Rent", "Internet", "Education", "Eating out", "Clothing", "Subscription", "Travel", "Other Fees"]
}

records = []

#data handling
def save():
    try:
        recs = [record.to_dict() for record in records]
        with open(JSON_FILE, "w") as f:
            json.dump(recs, f, indent=4)
        print(f"Saved to {JSON_FILE}")
    except Exception as e:
        print(f"Saving to JSON Error: {e}")


def load():
    global records

    if not os.path.exists(JSON_FILE):
        print(f"{JSON_FILE} not found!")
        return

    try:
        with open(JSON_FILE, "r") as f:
            data = json.load(f)
            for x in data:
                records.append(Record(x["id"], x["type"], x["date_time"], x["category"], x["amount"], x["note"]))
    except Exception as e:
        print(f"Loading from JSON Error: {e}")


# CRUD
#create
def add():
    print_header("ADD NEW RECORD")

    type = input("Income/expense: ").strip().lower()
    if type not in categories.keys():
        print("Type not found!")
        return

    print(f"Categories: {categories[type]}")
    cat = input("Category: ").strip().title()
    if cat not in categories[type]:
        print("Category not found!")
        return
    while True:
        amt = input("Amount: ").strip()
        try:
            amount = float(amt)
            if amount <= 0:
                print("Amount must be positive!")
                continue
            break
        except:
            print("Invalid input!")

    note=input("Note: ")
    id = len(records)+1
    rec = Record(id, type, datetime.now().strftime("%Y-%m-%d %H:%M"), cat, amount, note)
    records.append(rec)
    save()
    print("Record added.")

#read
def view():
    print_header("ALL RECORDS")
    if not records:
        print("No records.")
    else:
        print(f"{'id':<2} | {'type':<8} | {'date and time':<16} | {'category':<15} | {'amount':<8} | {'note'}")
        for x in records:
            print(x.info())

#update
def update():
    print_header("UPDATE RECORD")
    try:
        id = int(input("Enter id to update: "))
    except:
        print("Invalid id.")
        return
    found = False
    for x in records:
        if x.id == id:
            found = True
            print("Leave input blank to keep current value.")

            #edit type
            new_type = input(f"Type [{x.type}]: ").strip().lower()
            if new_type:
                if new_type in categories.keys():
                    x.type = new_type
                else:
                    print("Invalid type.")

            #edit category
            print(f"Categories: {categories[x.type]}")
            new_cat = input(f"Category [{x.category}]: ").strip().title()
            if new_cat:
                if new_cat in categories[x.type]:
                    x.category = new_cat
                else:
                    print("Invalid category.")

            #edit amount
            new_amount = input(f"Amount [{x.amount}]: ").strip()
            if new_amount:
                try:
                    amt = float(new_amount)
                    if amt > 0:
                        x.amount = amt
                    else:
                        print("Amount must be positive.")
                except:
                    print("Invalid amount.")
            
             #edit note
            new_note = input(f"Note [{x.note}]: ").strip()
            if new_note:
                x.note = new_note

            save()
            print(f"Record with id: {id} updated and saved.")

    if not found:
        print(f"There is no Record with id: {id}")
        return

#delete
def delete():
    print("DELETE RECORD")
    global records
    try:
        id = int(input("Enter id to delete: "))
    except:
        print("Invalid id.")
        return
    
    found=False
    for x in records:
        if x.id == id:
            records.remove(x)
            found=True
            break
    
    if found:
        save()
        print(f"Record with id: {id} deleted and saved.")
    else:
        print(f"Record with id: {id} not found!")


#analysis
def total_analysis():
    income=sum(x.amount for x in records if x.type == "income")
    expense=sum(x.amount for x in records if x.type == "expense")
    balance = income - expense

    if not records:
        print("No records to analyze.")
        return

    print_header("SUMMARY")
    print(f"""
    Total income: {income}
    Total expense: {expense}
    Balance: {balance}
    """)

def category_analysis():
    print_header("TOTAL BY CATEGORY")
    sums = {}

    if not records:
        print("No records to analyze.")
        return

    for x in records:
        if x.category not in sums:
            sums[x.category] = 0
        sums[x.category] += x.amount

    for x, y in sums.items():
        print(f"{x:<15} : {y}")


def print_header(title):
    print("\n" + "="*60)
    print(title)
    print("="*60)


load()
while True:
    print("\n==== EXPENSE MANAGER MENU ====")
    print("1. Add record")
    print("2. View records")
    print("3. Update record")
    print("4. Delete record")
    print("5. Total summary")
    print("6. Category analysis")
    print("0. Exit")
    choice = input("Choose: ")
    if choice == "1": add()
    elif choice == "2": view()
    elif choice == "3": update()
    elif choice == "4": delete()
    elif choice == "5": total_analysis()
    elif choice == "6": category_analysis()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")