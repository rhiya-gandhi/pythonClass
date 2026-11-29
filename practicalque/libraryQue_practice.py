from datetime import datetime
import time
import threading

class book():
    def __init__(self,Bid,title,author,copies):
        self.Bid=Bid
        self.title = title
        self.author = author
        self.__copies = copies

    def get_copies(self):
        return self.__copies

    def set_copies(self,copies):
        if copies > 0:
            self.__copies = copies
            print("new copies count :" , self.get_copies())
        else:
            print("invalid copies")

    def borrow_book(self):
        if self.__copies > 0:
            self.__copies -= 1
            self.borrow_date = datetime.now()
            print("borrowed date :",self.borrow_date)
            print("book borrowed succesfully")
        else:
            print("book copies not available ")

    def return_book (self):
        self.__copies += 1
        print("book returned successfully ")

    def find_a_book(self):
        try:
            Bid = int(input("enter book id to find: "))
            if Bid != 101:
                raise ValueError("Book not available ")
            print("book found")
        except ValueError as e :
            print("error: ",e)

    def display(self):
        print("Book id : ", self.Bid)
        print("Book title : ", self.title)
        print("Book author : ", self.author)
        print("Book copies : ", self.get_copies())

    def display_type(self):
        print("self help book: ", self.title)

class library:
    def __init__(self): 
        self.books = []
    def add_books(self,book):
        self.books.append(book)

    def display_books(self):
        for a_book in self.books:
            a_book.display()

class ebook(book):
    def display_type(self):
        print("electronic book: ", self.title)

def generate_report():
    print("generating report...")
    time.sleep(2)
    print("report generated successfully")

b1 = book(101,"man's search for meaning","victor",6)
e1 = ebook(102,"python programing","harry",10)
e1.display_type()
b1.display_type()
b1.display()
b1.set_copies(11)
b1.borrow_book()
print("copies left ", b1.get_copies())
b1.return_book()
print("copies left ", b1.get_copies())
l1 = library()
l1.add_books(b1)
l1.add_books(e1)
print("\n available books in library: ")
l1.display_books()
b1.find_a_book()
t1 = threading.Thread(target = generate_report)
t1.start()
print("\n main program running")
t1.join()
print("\n end of the program ")

