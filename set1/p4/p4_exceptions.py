# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P4 | 2026-11-22
def division():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if not (-float("inf") < a < float("inf") and -float("inf") < b < float("inf")):
            raise ValueError
        answer = a / b
    except ValueError:
        print("Invalid number.")
    except ZeroDivisionError:
        print("Division by zero is not allowed.")
    else:
        print("Answer:", answer)
    finally:
        print("Division finished.")

def read_file():
    filename = input("File path: ")
    try:
        with open(filename, encoding="utf-8") as handle:
            print(handle.read())
    except FileNotFoundError:
        print("File not found.")
    except (OSError, UnicodeError) as error:
        print("Cannot open file:", error)

def main():
    print("Kyerbie Adam Bautista | IV-BSIT C | P4")
    while True:
        try:
            choice = input("1 Divide | 2 Open file | 3 Exit: ")
            if choice == "1": division()
            elif choice == "2": read_file()
            elif choice == "3": return
            else: print("Invalid menu choice.")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return

if __name__ == "__main__":
    main()
