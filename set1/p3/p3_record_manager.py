# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P3 | 2026-11-22
def add(names, keys):
    name = " ".join(input("Name to add: ").split())
    if not name:
        print("A name is required.")
    elif name.lower() in keys:
        print("Duplicate name rejected.")
    else:
        names.append(name)
        keys.add(name.lower())
        print("Added", name)

def remove(names, keys):
    target = " ".join(input("Exact name to remove: ").split()).lower()
    for name in names:
        if name.lower() == target:
            names.remove(name)
            keys.remove(target)
            print("Removed", name)
            return
    print("No matching student.")

def search(names):
    text = input("Part of a name: ").strip().lower()
    found = [name for name in names if text and text in name.lower()]
    display(found)

def display(names):
    for number, name in enumerate(sorted(names, key=str.lower), 1):
        print(f"{number}. {name}")
    print("Total:", len(names))

def main():
    print("Kyerbie Adam Bautista | P3 | IV-BSIT C")
    names, keys = [], set()
    while True:
        choice = input("1 Add / 2 Remove / 3 Search / 4 All / 5 Exit: ")
        if choice == "1": add(names, keys)
        elif choice == "2": remove(names, keys)
        elif choice == "3": search(names)
        elif choice == "4": display(names)
        elif choice == "5": break
        else: print("Invalid selection.")

# A list keeps the students in their original spelling and insertion order.
# A set keeps only unique values, so keys contains lowercase names.
# The set checks duplicates while the list provides the names to display.
# Removing a student changes both collections so they stay consistent.

if __name__ == "__main__":
    main()
