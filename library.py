class Book:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year
        self.read_yet = False

    
    def __str__(self):
        return f'Name: {self.name}\nAuthor: {self.author}\nYear: {self.year}\nRead?: {self.read_yet}'

    
    def read(self):
        self.read_yet = True
        return self.read_yet
    
    
#преобразование объектов в словарь и обратно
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
    
    def add_book(self, book):
        self.books.append(book)
        
    def show_list(self):
        for number, book in enumerate(self.books):
            return f'\nbook № {number+1}\n{book}'
    
    def mark_read(self, book):
        book.read()
        
#преобразование объектов в словарь и обратно

    def to_dict(self):
        return {
            "library_name": self.library_name,
            "books": [book.to_dict() for book in self.books],
        }
#разобраться с добавлением книг в библиотеку, а так же с сохранением данных (claude)

    @classmethod
    def from_dict(cls, data):
        library = cls(data["library_name"])
        for item in data:
            library.add_book(Book.from_dict(item))
        return library
        