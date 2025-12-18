class Author:
    def __init__(self, name="", birth_year=0):
        self._name = name
        self._birth_year = birth_year

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def birth_year(self):
        return self._birth_year

    @birth_year.setter
    def birth_year(self, value):
        self._birth_year = value

class Book:
    def __init__(self, title="", author=None):
        self._title = title
        self._author = author if author is not None else Author()

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if isinstance(value, Author):
            self._author = value
        else:
            raise TypeError("Автор должен быть объектом класса Author")

    def get_author_info(self):
        return f"Автор: {self._author.name}, Год рождения: {self._author.birth_year}"

    def set_author_info(self, name, birth_year):
        self._author.name = name
        self._author.birth_year = birth_year


if __name__ == "__main__":
    author = Author("Джордж Оруэлл", 1903)
    book = Book("1984", author)
    print(book.get_author_info())

    new_author = Author("Михаил Булгаков", 1891)
    book.author = new_author
    print(book.get_author_info())

    book.set_author_info("Энтони Бёрджесс", 1917)
    print(book.get_author_info())