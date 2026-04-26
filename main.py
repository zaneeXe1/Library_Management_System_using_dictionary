from add_books import add
from issue_books import issue
from show_books import show
from return_books import return_book

def library():
    menu = {
        1: add,
        2: show,
        3: issue,
        4: return_book
    }
    
    while True:
        print("\n1. Add Book")
        print("2. Show Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        
        if choice == 5:
            print("Thank you")
            break
        elif choice in menu:
            menu[choice]()
        else:
            print("Invalid choice")

library()