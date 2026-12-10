
def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to escape from three rooms.")
    print()


def play_room1():
    has_key = False
    hints_left = 2

    while True:
        print()
        print("ROOM 1")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            if has_key:
                print("You use the key. The door opens!")
                print("You entered Room 2!")
                return
            else:
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print("There is nothing else under the table.")
            else:
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print("The window is too high to reach.")

        elif choice == "4":
            if hints_left > 0:
                print("Hint: Look under the table.")
                hints_left -= 1
                print("Hints left:", hints_left)
            else:
                print("You have no hints left!")

        else:
            print("Invalid choice!")


def play_room2():
    hints_left = 2

    while True:
        print()
        print("ROOM 2")
        print("1. Look behind the painting")
        print("2. Enter the door code")
        print("3. Check the bookshelf")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            print("You found a note!")
            print("The code is 2580.")

        elif choice == "2":
            code = input("Enter the four-digit code: ")

            if code == "2580":
                print("Correct code!")
                print("The door opens!")
                print("You entered Room 3!")
                return
            else:
                print("Wrong code! Try again.")

        elif choice == "3":
            print("The bookshelf is empty.")

        elif choice == "4":
            if hints_left > 0:
                print("Hint: Look behind the painting.")
                hints_left -= 1
                print("Hints left:", hints_left)
            else:
                print("You have no hints left!")

        else:
            print("Invalid choice!")


def play_room3():
    has_key = False
    hints_left = 2

    while True:
        print()
        print("ROOM 3")
        print("1. Check the door")
        print("2. Open the drawer")
        print("3. Look under the carpet")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            if has_key:
                print("You use the key.")
                print("The final door opens!")
                print("Congratulations! You escaped all three rooms!")
                return
            else:
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print("The drawer is empty.")
            else:
                print("You found the final key!")
                has_key = True

        elif choice == "3":
            print("There is nothing under the carpet.")

        elif choice == "4":
            if hints_left > 0:
                print("Hint: Try opening the drawer.")
                hints_left -= 1
                print("Hints left:", hints_left)
            else:
                print("You have no hints left!")

        else:
            print("Invalid choice!")


def main():
    show_intro()

    play_room1()
    play_room2()
    play_room3()


main()

