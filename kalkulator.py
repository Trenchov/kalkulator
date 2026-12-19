def sobiranje(a, b):
    return a + b
def odzemanje(a, b):
    return a - b
def mnozenje(a, b):
    return a * b
def delenje(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b
def vnesi_broj(poraka):
    while True:
        try:
            return float(input(poraka))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    return None        

operacii = {"+": sobiranje, "-": odzemanje, "*": mnozenje, "/": delenje}

print("Welcome to the calculator!")
while True:
    znak = input("Enter an operation (+, -, *, /) or 'exit' to quit: ")
    if znak == "exit":
        print("Exiting the calculator. Goodbye!")
        break
    if znak not in operacii:
        print("Invalid operation. Please enter a valid operation.")
        continue
    

    a = vnesi_broj("Enter the first number: ")
    b = vnesi_broj("Enter the second number: ")

    result = operacii[znak](a, b)
    print(f"Result: {result}")

print(sobiranje(5, 3))
print(odzemanje(5, 3))
print(mnozenje(5, 3))
print(delenje(5, 3))



