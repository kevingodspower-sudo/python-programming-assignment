# simple_calculator.py - Client 29

def launch_calculator():
    print("🎪🎪🎪🎪🎪")
    print("Basic Micro-Architecture Numerical Calculator")
    print("🎪🎪🎪🎪🎪")
    
    while True:
        print("\nOptions:\n[A] Add\n[B] Subtract\n[C] Multiply\n[D] Divide\n[E] Stop")
        action_flag = input("Select an alphabetical execution path (A-E): ").strip().upper()
        if action_flag == 'E':
            print("Closing utility system...")
            break
        valid_options = ['A', 'B', 'C', 'D']
        
        if action_flag not in valid_options:
            print("Selection error index bounds exception. Choose accurately.")
            continue
            
        try:
            val_first = float(input("Enter the first math digit element: "))
            val_second = float(input("Enter the second math digit element: "))
            
            if action_flag == 'A':
                computation = val_first + val_second
                print(f"Computed Calculation: {val_first} + {val_second} = {computation}")
            elif action_flag == 'B':
                computation = val_first - val_second
                print(f"Computed Calculation: {val_first} - {val_second} = {computation}")
            elif action_flag == 'C':
                computation = val_first * val_second
                print(f"Computed Calculation: {val_first} * {val_second} = {computation}")
            elif action_flag == 'D':
                if val_second == 0:
                    print("Mathematical Exception Handled: Division by zero is undefined.")
                else:
                    computation = val_first / val_second
                    print(f"Computed Calculation: {val_first} / {val_second} = {computation}")
                    
        except ValueError:
            print("Formatting Error Block: Alphabetical strings cannot be mathematically computed.")

if __name__ == '__main__':
    launch_calculator()
