# rock_paper_scissors.py - Client 29
import random

def run_match():
    print("🎪🎪🎪🎪🎪")
    print("Interactive Rock, Paper, Scissors Terminal Application")
    print("🎪🎪🎪🎪🎪")
    
    valid_moves = ["rock", "paper", "scissors"]
    
    while True:
        user_command = input("Enter rock, paper, or scissors (or enter 'exit' to quit): ").strip().lower()
        
        if user_command == 'exit':
            print("Closing application framework. Goodbye!")
            break
            
        if user_command not in valid_moves:
            print("Input code unknown. Please verify word construction and try again.\n")
            continue
            
        # Select computer element randomly
        ai_move = random.choice(valid_moves)
        print("Your Move: " + user_command)
        print("Computer Move: " + ai_move)
        
        # Determine score outcomes via conditional logic rules
        if user_command == ai_move:
            print("Outcome: The round ended in a gridlock tie!")
        elif (user_command == "rock" and ai_move == "scissors") or \
             (user_command == "scissors" and ai_move == "paper") or \
             (user_command == "paper" and ai_move == "rock"):
            print("Outcome: Victory! You won this specific round.")
        else:
            print("Outcome: Defeat. The computer won this round.")
        print("🎪🎪🎪🎪🎪\n")

if __name__ == '__main__':
    run_match()
