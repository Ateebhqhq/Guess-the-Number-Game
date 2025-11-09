import random
import sys

def randomize():
    random_integar = random.randint(1, 20)
    return random_integar

def taking_input():
    try:
        user_input = input("Enter a number.\n")
        return user_input
    except ValueError as e:
        print("Error found: {e}")
        sys.exit(1)

    except Exception as e:
        print("Error spotted: {e}")
        sys.exit(1)

    except KeyboardInterrupt as e:
        print("The user pressed Ctrl+C and exited the program.")
        sys.exit(1)


def compare_integars(random_integar, user_input):
    if random_integar == user_input:
        print("Congratulations!!! You have correctly guessed the number :O.")
        exit(0)
    elif random_integar > user_input:
        print("Too low!. Give it an another try.")
        
    elif random_integar < user_input:
        print("Too high! Go ahead and Retry.")

        

if __name__ == "__main__":
    print("==================================")
    print("  Welcome to 'Guess the number!' \n"
        "  Press 'q' to exit. ")
    print("==================================")
    ran_int = randomize()

    while (1):
        
        user_input = taking_input()
        if user_input == 'q':
            break
        user_input_int = int(user_input)
        compare_integars(ran_int, user_input_int)

        
        