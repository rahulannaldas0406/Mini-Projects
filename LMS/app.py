#Library managment System 

#we neeed make for User and manager 
#From user side shows like journals--> Scholarly / Academic Journals,Trade / Professional Journals,Popular Magazines,Newspapers,Journals of Commentary / Opinion 

class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.issued=False


class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
        print(f"'{book.title}' added succesfuly")

    def show_books(self):
        if not self.books:
            print("No books available in library")
            return 
        print("\n======================")

        for book in self.books:
            status="issued" if book.issued else "Available"
            print((f"title:{book.title}| Author:{book.author}|status:{status}"))

    def issue_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                if not book.issued:
                    book.issued=True
                    print(f"{book.title} Issued Successfully")
                    return

                else:
                    print(f"{book.title} is already issued")
                    return 
        print("Book not found")


    def return_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                if book.issued:
                    book.issued=False
                    print(f"'{book.title}' returned successfully")
                    return
                else:
                    print(f"'{book.title}' wasn't not issued")
                    return
                

        print("Book not found")

    def search_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                status="issued" if book.issued else "Available"
                print("\nBook Found")
                print(f"title:{book.title}")
                print(f"Author:{book.author}")
                print(f"status:{status}")
                return
        print("Book Not found")

    def remove_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                self.books.remove(book)
                print(f"'{book.title}' removed successfully")
                return
        print("Not found book")

library=Library()

while True :
    print("\n=====LIBRARY MANAGMENT SYSTEM=======")
    print("1 Add Book")
    print("2 Show Book")
    print("3 Issue Book") 
    print("4 Return Book")
    print("5 search Book")
    print("6 Remove Book")
    print("7 Exit")
    choice=input("Enter your Choice:")

    if choice=="1":
        title=input("Enter Book Title:")
        author=input("Enter Author Name:")
        book=Book(title,author)
        library.add_book(book)
    elif choice=="2":
        library.show_books()
    elif choice=="3":
        title=input("Enter Book title issued:")
        library.issue_book(title) 
    elif choice=="4":
        title=input("Enter Book Title return:")
        library.return_book(title)
    elif choice=="5":
        title=input("Enter book Title to search:")
        library.search_book(title)
    elif choice=="6":
        title=input("Enter a book Title to remove:")
        library.remove_book(title)
    elif choice=="7":
        print("Thank you for using library Management System")
        break 
    else:
        print("Invalid Choice,Please enter 1-7")


'''==========Completed Successfully====================='''

