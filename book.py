from abc import ABC, abstractmethod


class IDisplayable(ABC):
    @abstractmethod
    def show_info(self):
        pass


class Book(IDisplayable):
    def __init__(self, id, title, author, quantity):
        if quantity < 0:
            raise ValueError("Số lượng sách không được âm")
        self.id = id
        self.title = title
        self.author = author
        self.__quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    def increase_quantity(self):
        self.__quantity += 1

    def decrease_quantity(self):
        if self.__quantity <= 0:
            raise ValueError(f"Sách '{self.title}' đã hết, không thể cho mượn")
        self.__quantity -= 1

    def show_info(self):
        print(f"{self.id} | {self.title} | {self.author} | {self.__quantity}")