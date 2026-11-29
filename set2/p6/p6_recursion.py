# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P6 | 2026-11-22
# Base: 0! = 1. Recursive call multiplies n by factorial(n-1).
def factorial(n):
    if n == 0: return 1
    return n * factorial(n - 1)

# Bases: F(0)=0 and F(1)=1. Recursive calls find the previous two terms.
def fibonacci(n):
    if n < 2: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Base: sum to 0 is 0. Recursive call sums to n-1.
def sum_numbers(n):
    if n == 0: return 0
    return n + sum_numbers(n - 1)

# Bases: empty list is False; matching first item is True. Recurse on the tail.
def search(items, target):
    if not items: return False
    if items[0] == target: return True
    return search(items[1:], target)

def main():
    print("Kyerbie Adam Bautista | IV-BSIT C | P6")
    print("Fibonacci starts at F(0)=0, F(1)=1. Enter n from 0 to 20.")
    while True:
        choice = input("1 Factorial | 2 Fibonacci | 3 Sum | 4 Search | 5 Exit: ").strip()
        if choice == "5": break
        try:
            if choice in ("1", "2", "3"):
                n = int(input("n: "))
                if not 0 <= n <= 20: raise ValueError("Use n from 0 to 20.")
                if choice == "1": print("Factorial:", factorial(n))
                elif choice == "2":
                    print("Fibonacci:", fibonacci(n))
                    terms = [fibonacci(i) for i in range(n)]
                    print("First", n, "terms:", terms)
                else: print("Sum:", sum_numbers(n))
            elif choice == "4":
                items = input("List items separated by spaces (maximum 100): ").split()
                if len(items) > 100: raise ValueError("Use at most 100 items.")
                print("Found:", search(items, input("Target: ")))
            else: print("Invalid selection.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
