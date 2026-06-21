from library import Library


def input_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Số lượng không được âm. Vui lòng nhập lại")
                continue
            return value
        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên")


def add_book(lib):
    id = input("Mã sách: ").strip()
    title = input("Tên sách: ").strip()
    author = input("Tác giả: ").strip()
    quantity = input_int("Số lượng: ")
    try:
        lib.add_book(id, title, author, quantity)
        print("Thêm sách thành công")
    except ValueError as e:
        print(e)


def view_books(lib):
    lib.view_books()


def search_book(lib):
    id = input("Nhập mã sách: ").strip()
    book = lib.find_book(id)
    if book:
        print("Đã tìm thấy sách")
        book.show_info()
    else:
        print("Book not found: không tìm thấy sách")


def delete_book(lib):
    id = input("Nhập mã sách cần xóa: ").strip()
    try:
        lib.delete_book(id)
        print("Xóa sách thành công")
    except KeyError as e:
        print(e.args[0])


def add_student(lib):
    id = input("Mã sinh viên: ").strip()
    name = input("Họ tên: ").strip()
    class_name = input("Lớp: ").strip()
    try:
        lib.add_student(id, name, class_name)
        print("Thêm sinh viên thành công")
    except ValueError as e:
        print(e)


def view_students(lib):
    lib.view_students()


def search_student(lib):
    id = input("Nhập mã sinh viên: ").strip()
    student = lib.find_student(id)
    if student:
        print("Đã tìm thấy sinh viên")
        student.show_info()
    else:
        print("Không tìm thấy sinh viên")


def delete_student(lib):
    id = input("Nhập mã sinh viên cần xóa: ").strip()
    try:
        lib.delete_student(id)
        print("Xóa sinh viên thành công")
    except KeyError as e:
        print(e.args[0])


def borrow_book(lib):
    student_id = input("Nhập mã sinh viên: ").strip()
    book_id = input("Nhập mã sách: ").strip()
    try:
        lib.borrow_book(student_id, book_id)
        print("Mượn sách thành công")
    except (KeyError, ValueError) as e:
        print(e.args[0] if e.args else str(e))


def return_book(lib):
    student_id = input("Nhập mã sinh viên: ").strip()
    book_id = input("Nhập mã sách: ").strip()
    try:
        lib.return_book(student_id, book_id)
        print("Trả sách thành công")
    except (KeyError, ValueError) as e:
        print(e.args[0] if e.args else str(e))


def show_menu():
    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")


def main():
    lib = Library()
    actions = {
        "1": add_book,
        "2": view_books,
        "3": search_book,
        "4": delete_book,
        "5": add_student,
        "6": view_students,
        "7": search_student,
        "8": delete_student,
        "9": borrow_book,
        "10": return_book,
    }
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "0":
            print("Tạm biệt")
            break
        action = actions.get(choice)
        if action:
            action(lib)
        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()