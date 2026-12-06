while True:
    print("\n ======== Personal Notes Manager ========")
    print("1. Add a New Note")
    print("2. View All Notes")
    print("3. exit")

    choice = input("Choose an option: ")

    # 1. Add a New Note
    if choice == "1":
        note = input("Enter your Note: ")

        with open("notes.txt", "a") as file:
            file.write(note + "\n")

        print("Note Saved Successfully!")

    # 2. View All Notes
    elif choice == "2":

        with open("notes.txt", "a") as file:
            pass

        with open("notes.txt", "r") as file:
            content = file.read()

        if content == "":
            print("No Notes Found!")

        else:
            print("\nYour Notes: ")
            print(content)

    # 3. Exit
    elif choice == "3":
        print("Thank you for using Notes Manager!")
        break

    else:
        print("Invalid Choice! Please try again...")