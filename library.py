from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = {}
        self.students = {}

    def add_book(self, id, title, author, quantity):
        if id in self.books:
            raise ValueError(f"Mã sách {id} đã tồn tại")
        self.books[id] = Book(id, title, author, quantity)

    def view_books(self):
        if not self.books:
            print("Danh sách sách trống")
            return
        for book in self.books.values():
            book.show_info()

    def find_book(self, id):
        return self.books.get(id)

    def delete_book(self, id):
        if id not in self.books:
            raise KeyError(f"Book not found: không tìm thấy sách có mã {id}")
        del self.books[id]

    def add_student(self, id, name, class_name):
        if id in self.students:
            raise ValueError(f"Mã sinh viên {id} đã tồn tại")
        self.students[id] = Student(id, name, class_name)

    def view_students(self):
        if not self.students:
            print("Danh sách sinh viên trống")
            return
        for student in self.students.values():
            student.show_info()

    def find_student(self, id):
        return self.students.get(id)

    def delete_student(self, id):
        if id not in self.students:
            raise KeyError(f"Không tìm thấy sinh viên có mã {id}")
        del self.students[id]

    def borrow_book(self, student_id, book_id):
        student = self.find_student(student_id)
        book = self.find_book(book_id)
        if student is None:
            raise KeyError(f"Không tìm thấy sinh viên có mã {student_id}")
        if book is None:
            raise KeyError(f"Book not found: không tìm thấy sách có mã {book_id}")
        book.decrease_quantity()
        student.borrowed_books.append(book_id)

    def return_book(self, student_id, book_id):
        student = self.find_student(student_id)
        book = self.find_book(book_id)
        if student is None:
            raise KeyError(f"Không tìm thấy sinh viên có mã {student_id}")
        if book is None:
            raise KeyError(f"Book not found: không tìm thấy sách có mã {book_id}")
        if book_id not in student.borrowed_books:
            raise ValueError(f"Sinh viên {student_id} chưa mượn sách {book_id}")
        book.increase_quantity()
        student.borrowed_books.remove(book_id)