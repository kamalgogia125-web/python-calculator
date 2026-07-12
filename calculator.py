class Calculator:
    def __init__(self):
        self.history = []
    def add(self, a, b):
      result = a + b
      self.history.append(f"{a} + {b} = {result}")
      return result
    def subtract(self, a, b):
       result = a - b
       self.history.append(f"{a} - {b} = {result}")
       return result
    def multiplication(self, a , b):
       result = a * b
       self.history.append(f"{a} * {b} = {result}")
       return result
    def division(self, a, b):
       try:
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
       except ZeroDivisionError:
           return "Error: cannot be divided into zero"
    def show_history(self):
        if not self.history:
            print("No calculations yet.")
        else:
            print("\n--- History ---")
            for item in self.history:
                print(item)
calc = Calculator()
while True:
    print("\n--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Show History")
    print("6. Quit")
    
    choice = input("Enter your choice (1-6): ")
    
    if choice == '6':
        print("Goodbye!")
        break
    elif choice == '5':
            calc.show_history()
            continue
        
   
    if choice in ['1', '2', '3', '4']:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            
            if choice == '1':
                print("Result:", calc.add(num1, num2))
            elif choice == '2':
                print("Result:", calc.subtract(num1, num2))
            elif choice == '3':
                print("Result:", calc.multiplication(num1, num2))
            elif choice == '4':
                print("Result:", calc.division(num1, num2))
                    
                
        except ValueError:
            print("Invalid input! Please enter numerical values.")
    else:
        print("Invalid choice! Please select a valid option from the menu.")