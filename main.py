from library.library import Library
def librarian_menu(lib):
    while True:
        print("\n----Librarian Menu---")
        print("1. Add Book:")
        print("2. Remove Book:")
        print("3. Display Books:")
        print("4. Back:")

        choice=int(input("Enter the choice:"))

        if choice==1:
            lib.add_book()
        elif choice==2:
            lib.remove_book()
        elif choice==3:
            lib.display_books()
        elif choice==4:
            break
        else:
            print("Invalid choice")

def user_menu(lib):
    while True:
        print("\n---User Menu---")
        print("1. Register User:")
        print("2 Borrow Book:")
        print("3 Return Book:")
        print("4 Back:")

        choice=int(input("enter the choice"))

        if choice==1:
            lib.add_user()
        elif choice==2:
            lib.borrow_book()
        elif choice==3:
            lib.return_book()
        elif choice==4:
            break
        else:
            print("Invalid choice")


lib=Library()

while True:
    print("\n ===Library Mangemnt System===")
    print("1. Librarian")
    print("2.User")
    print("3 Exit")

    choice=int(input("Enter choice"))

    if choice==1:
        librarian_menu(lib)
    elif choice==2:
        user_menu(lib)
    elif choice==3:
        print("Exiting system")
        break
    else:
        print("Invalid choice")




