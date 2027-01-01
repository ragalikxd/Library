import json

from pathlib import Path
from library import Book, Library


def initialize_storage():
    
    file_path = Path("storage.json")
      
    if not file_path.is_file():
        users_library_name = input("Введите название библиотеки: ")
        library = Library(users_library_name)
        
        json_skeleton = library.to_dict()
        
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(json_skeleton, file, ensure_ascii=False, indent=4)


def save(library):
    with open("storage.json", 'w', encoding='utf-8') as file:
        json.dump(library.to_dict(), file, indent=4, ensure_ascii=False)


def load_data():
    with open("storage.json", 'r', encoding='utf-8') as file:
        data = json.load(file)
    return Library.from_dict(data)


def create_a_book(library):
    try:
        name = input('Введите название книги: ').strip()
        author = input('Введите автора книги: ').strip()
        year = int(input('Введите год написания книги: '))
    except ValueError:
        print("\nВведен не корректный формат данных")
        return
    
    try:
        book = Book(name, author, year)
    except ValueError as error:
        print(error)
        return

    library.add_book(book)
    save(library)
    print("\nКнига успешно добавлена!")
    
    

def mark_read_book(library, book):
    if book.read_yet:
        print("\nКнига уже отмечена как прочитанная")
    else:
        library.mark_read(book)
        save(library)
        print("\nКнига успешно отмечана как прочитанная!")
        

def delete_book(library, book):
    library.delete_book(book)
    save(library)
    print("\nКнига успешно удалена!")


        
def select_book(library, phrase):
    books_list = library.show_list()
    if not library.books:
        print("\nВ библиотеке пока нет книг")
        return None 
    
    else:           
        for index, book in enumerate(books_list):
            print(f'\nBook №{index + 1}\n{book}')
    
        try:
            users_num = int(input(phrase))
        except ValueError:
            print("\nВведено не корректное значение")
            return None
        
        if 1 <= users_num <= len(books_list):
            return books_list[users_num - 1]
        else:
            print("\nВведено не корректное число")
        


def main_menu():
    print('\n==== LIBRARY ====\n')
    print('1. Добвить книгу')
    print('2. Показать список книг')
    print('3. Найти книгу')
    print('4. Отметить книгу прочитанной')
    print('5. Удалить книгу')
    print('0. Выход')


def main():
    
    initialize_storage()

    library = load_data()
    
    while True:
        main_menu()
        user_selection = input("\nВыберете пункт меню: ")
        
        if user_selection == '1':
            create_a_book(library)
            
        elif user_selection == '2':
            if not library.books:
                print("\nВ библиотеке пока нет книг")
            else:
                print(f'\nКниги библиотеки {library}:')
                for number, book in enumerate(library.show_list()):
                    print(f'\nbook № {number+1}\n{book}')
                    
        elif user_selection == '3':
            if not library.books:
                print("\nВ библиотеке пока нет книг")
            else:
                users_title = input("\nВведите название книги: ")
                books_list = library.search_book(users_title)
                if not books_list:
                    print(f'\nНе найдено книг по запросу - ({users_title})')
                for book in books_list:
                    print(f'\n{book}')
        
        elif user_selection == '4':
            selected_book = select_book(library, "\nВыберете книгу которую хотите отметить прочитанной")
            if selected_book is None:
                continue
            else:
                mark_read_book(library, selected_book)
        
        elif user_selection == "5":
            selected_book = select_book(library, "\nВыберете книгу которую хотите удалить")
            if selected_book is None:
                continue
            else:
                delete_book(library, selected_book)      

        elif user_selection == '0':
            break
        
if __name__ == '__main__':
    main()
    