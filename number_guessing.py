# number_guessing.py - Client 29
import random

def start_guessing_session():
    print("🎪🎪🎪🎪🎪")
    print("The system engine has locking positions on a target sequence value.")
    print("Can you guess the secret number from 1 to 100?")
    print("🎪🎪🎪🎪🎪")
    
    hidden_integer = random.randint(1, 100)
    tracked_turns = 0
    
    while True:
        try:
            user_attempt = int(input("Type down your predicted number integer: "))
            tracked_turns = tracked_turns + 1
            
            if user_attempt == hidden_integer:
                print(f"Congratulations! You discovered the hidden tracking number in {tracked_turns} attempts.")
                break
            elif user_attempt > hidden_integer:
                print("Instruction Matrix: That choice is too high. Choose lower numerical fields.")
            else:
                print("Instruction Matrix: That choice is too low. Choose higher numerical fields.")
                
        except ValueError:
            print("System Data Rejection: Input value parsing error. Enter standard integers only.")

if __name__ == '__main__':
    start_guessing_session()
