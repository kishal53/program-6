import os

class JournalManager:
    def __init__(self, filename='journal.txt'):
        self.filename = filename

    def Add(self):
        entry = input("Enter your journal entry: ")
        try:
            with open(self.filename, 'a') as f:
                f.write(f"{entry}\n")
            print("Entry added successfully!")
        except IOError as e:
            print(f"Error adding entry: {e}")

    def View(self):
        try:
            with open(self.filename, 'r') as f:
                entries = f.readlines()
                if not entries:
                    print("No entries found in the journal.")
                else:
                    print("\n--- Journal Entries ---")
                    for entry in entries:
                        print(entry.strip())
                    print("-----------------------")
        except FileNotFoundError:
            print("No journal entries found. Start by adding a new entry!.")
        except IOError as e:
            print(f"Error reading journal: {e}")

    def Search(self):
        keyword = input("Enter keyword to search: ").lower()
        found_entries = []
        try:
            with open(self.filename, 'r') as f:
                for line in f:
                    if keyword in line.lower():
                        found_entries.append(line.strip())

            if not found_entries:
                print(f"No entries found matching '{keyword}'.")
            else:
                print(f"\n--- Search Results for '{keyword}' ---")
                for entry in found_entries:
                    print(entry)
                print("--------------------------------------")
        except FileNotFoundError:
            print("No journal file found. Please add an entry first.")
        except IOError as e:
            print(f"Error searching journal: {e}")

    def Delete(self):
        confirmation = input("Are you sure you want to delete all entries? (yes/no): ").lower()
        if confirmation == 'yes':
            try:
                if os.path.exists(self.filename):
                    os.remove(self.filename)
                    print("All entries deleted successfully!")
                else:
                    print("No journal file to delete.")
            except OSError as e:
                print(f"Error deleting journal file: {e}")
        else:
            print("Deletion cancelled.")


print("Welcome to Personal Journal Manager!")

obj = JournalManager()

while True:
    print("\nPlease select an option:")
    print("1. Add a New Entry")
    print("2. View all entries")
    print("3. Search for an entry")
    print("4. Delete all entries")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 5.")
        continue

    match choice:
        case 1:
            obj.Add()
        case 2:
            obj.View()
        case 3:
            obj.Search()
        case 4:
            obj.Delete()
        case 5:
            print("Thank you for using Personal Journal Manager. Goodbye!")
            break
        case _:
            print("Invalid choice. Please enter a number between 1 and 5.")