from books import BOOK
from users import USER
from library import LIBRARY

LIBRARY=LIBRARY()

#Instances
book1 = BOOK("001", "Phyton for Dummies", "Juan Perez", "Santillan")
book2 = BOOK("002", "OOP fundamentals", "Miguel Ortega", "E.A.")
user1= USER("001", "Fernanda Obregon")

LIBRARY.add_book(book1)
LIBRARY.add_users(user1)
LIBRARY.add_book(book2)

LIBRARY.show_books()

#The system must allow to register new books
#The system must allow to register new users
#The system must allow a boook to be borrowed by an user
#A book that has already been borrowed cannot be borrowed again until it is returned
#The system must allow a book to be returned and made available for borrowing again

