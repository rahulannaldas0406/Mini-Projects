#Library managment System 

#we neeed make for User and manager 
#From user side shows like journals--> Scholarly / Academic Journals,Trade / Professional Journals,Popular Magazines,Newspapers,Journals of Commentary / Opinion 

class Book:
    def __init__(self,name,roolno):
        self.name=name 
        self.rollno=self.rollno



class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
        print(f"{book.title}","added succesfuly")

    def show_books(self):
        


while True :
    