from datetime import datetime


class Book:
    def __init__(self, name, author, year):
        if not isinstance(name, str):
            raise ValueError("\nВведено не корректное название книги")
        elif not isinstance(author, str):
            raise ValueError("\nВведен не корреткный автор книги")
        elif year < 1 or year > datetime.now().year:
            raise ValueError("\nВведен не корректный год")
        
        self.name = name
        self.author = author
        self.year = year
        self.read_yet = False

    
    def __str__(self):
        return f'Name: {self.name}\nAuthor: {self.author}\nYear: {self.year}\nRead?: {self.read_yet}'

    
    def read(self):
        self.read_yet = True
        return self.read_yet
    
    
    def to_dict(self):
        return {
            "name": self.name,
            "author": self.author,
            "year": self.year,
            "is_read": self.read_yet,
        }


    @classmethod
    def from_dict(cls, data):
        book = cls(data["name"], data["author"], data["year"])
        book.read_yet = data["is_read"]
        
        return book


class Library():
    def __init__(self, library_name):
        self.library_name = library_name
        self.books = []
        
    def __str__(self):
        return self.library_name
    
    def add_book(self, book):
        self.books.append(book)
        
    def show_list(self):
        return self.books
    
    def search_book(self, users_title):
        result = []
        lower_users_title = users_title.lower()
        for book in self.show_list():
            if lower_users_title in book.name.lower():
                result.append(book)
        return result
    
    def mark_read(self, book):
        book.read()
        
    def delete_book(self, book):
        self.show_list().remove(book)
            
                

    def to_dict(self):
        return {
            "library_name": self.library_name,
            "books": [book.to_dict() for book in self.books],
        }


    @classmethod
    def from_dict(cls, data):
        library = cls(data["library_name"])
        for item in data["books"]:
            library.add_book(Book.from_dict(item))
        return library
        