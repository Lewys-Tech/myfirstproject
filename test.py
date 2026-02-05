# Simple Python Program
# A basic calculator that performs addition, subtraction, multiplication, and division

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def main():
    """Main function to run the calculator"""
    print("=== Simple Calculator ===")
    print("Enter two numbers and choose an operation")
    
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print("\nChoose an operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        if choice == '1':
            print(f"\n{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"\n{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == '3':
            print(f"\n{num1} * {num2} = {multiply(num1, num2)}")
        elif choice == '4':
            print(f"\n{num1} / {num2} = {divide(num1, num2)}")
        else:
            print("\nInvalid choice! Please select 1, 2, 3, or 4.")
    
    except ValueError:
        print("Invalid input! Please enter valid numbers.")

if __name__ == "__main__":
    main()
