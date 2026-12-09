
def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False
    hints_left = 2

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")

                print("You escaped the room! you escaped successfully! ")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            if hints_left > 0:
                if has_key:
                    print()
                    print("Hint: You already have the key. Try the door!")
                else:
                    print()
                    print("Hint: Maybe you should look under the table.")

                hints_left -= 1
                print("Hints left:", hints_left)
            else:
                print()
                print("You have no hints left!")

        else:
            print()
            print("Invalid choice! Please choose 1, 2, 3, or 4.")


def main():
    show_intro()
    play_room()


main()
