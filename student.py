from book import IDisplayable


class Person:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class Student(Person, IDisplayable):
    def __init__(self, id, name, class_name):
        super().__init__(id, name)
        self.class_name = class_name
        self.borrowed_books = []

    def show_info(self):
        print(f"{self.id} | {self.name} | {self.class_name}")