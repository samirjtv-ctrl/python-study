# week1/calculator.py

def start_calculator():
    print("--- Dexter's Python Calculator (Pro Version) ---")
    print("Type 'exit' to close the app.")
    
    while True:
        print("\n--- New Calculation ---")
        try:
            val1 = input("Enter first number (or 'exit'): ").lower().strip()
            if val1 == 'exit': break
            num1 = float(val1)

            op = input("Enter operation (+, -, *, /): ").strip()
            
            val2 = input("Enter second number: ").strip()
            num2 = float(val2)

            if op == "+":
                result = num1 + num2
            elif op == "-":
                result = num1 - num2
            elif op == "*":
                result = num1 * num2
            elif op == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero!")
                    continue
                result = num1 / num2
            else:
                print("Invalid operation!")
                continue

            print(f"Result: {result}")
            
        except ValueError:
            print("Error: Invalid input. Please enter numbers or 'exit' to quit.")

    print("Thanks for using Dexter's Calculator. Goodbye!")

if __name__ == "__main__":
    start_calculator()
