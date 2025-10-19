from models.book import Book
from models.member import Member
from models.student import Student
from models.librarian import Librarian
from models.staff import Staff

if __name__ == '__main__':
    # harryPotter = Book("Harry Potter","J. K. Rowling",'fantacy001')
    # print(harryPotter.isbn)
    # print(harryPotter.is_issued)
    # print(harryPotter.get_title())

    # member1 = Member("Mohanlal", "2255")
    # print(member1.name)

    student1 = Student('Amar', '123', 9988779988)
    print(student1.name)
    student1.display_role()

    # student1.dummyFunction()

    librarian_obj = Librarian("Akbar", 'lib007')
    print(librarian_obj.name)
    librarian_obj.display_role()

    staff_obj = Staff('Antony', 'staff007')
    staff_obj.display_role()





