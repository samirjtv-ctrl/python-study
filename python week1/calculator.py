# week1/calculator.py

def start_calculator():
    print("--- Dexter's Python Calculator ---")
    
    try:
        # Pedimos los datos
        num1 = float(input("Enter first number: "))
        op = input("Enter operation (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        # Lógica de las operaciones
        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            # Validación importante: no dividir por cero
            if num2 == 0:
                print("Error: Cannot divide by zero!")
                return
            result = num1 / num2
        else:
            print("Invalid operation!")
            return

        print(f"Result: {result}")
        
    except ValueError:
        # Si el usuario escribe letras, cae aquí en vez de dar un error feo
        print("Error: Please enter valid numbers (integers or decimals).")

if __name__ == "__main__":
    start_calculator()


