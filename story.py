def start_game():
    print("\nYou wake up in a strange forest with three paths ahead.")
    print("Do you want to go 'left', 'right', or 'forward'?")
    choice = input("> ").lower()

    if choice == "left":
        left_path()
    elif choice == "right":
        right_path()
    elif choice == "forward":
        forward_path()
    else:
        print("Invalid choice. Try again.")
        start_game()

def left_path():
    print("\nYou walk left and find a sleeping dragon.")
    print("Do you want to 'sneak' past it or try to 'fight' it?")
    choice = input("> ").lower()

    if choice == "sneak":
        print("You sneak quietly... and pass safely.")
        print("You find a hidden cave filled with gold. You win!")
    elif choice == "fight":
        print("You swing your sword at the dragon...")
        print("It wakes up angry and burns you. You lose.")
    else:
        print("Invalid choice. Try again.")
        left_path()

def right_path():
    print("\nYou go right and find a river with a broken bridge.")
    print("Do you want to try to 'jump' across or try to 'build' a raft?")
    choice = input("> ").lower()

    if choice == "jump":
        print("You jump but fall into the river and get swept away. You lose.")
    elif choice == "build":
        print("You gather logs and build a raft. You cross safely.")
        print("On the other side, a village welcomes you. You win!")
    else:
        print("Invalid choice. Try again.")
        right_path()

def forward_path():
    print("\nYou walk forward and see a strange glowing portal.")
    print("Do you want to 'enter' the portal or 'turn back'?")
    choice = input("> ").lower()

    if choice == "enter":
        print("You step into the portal...")
        print("You are transported home safely. You win!")
    elif choice == "turn back":
        print("You turn around but the path disappears.")
        print("You are lost in the forest forever. You lose.")
    else:
        print("Invalid choice. Try again.")
        forward_path()

def play():
    while 10:
        start_game()
        print("\nDo you want to play again? (yes/no)")
        replay = input("> ").lower()
        if replay != "yes":
            print("Thanks for playing!")
            break

play()
