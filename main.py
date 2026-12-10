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
    name = input('Введите название книги: ')
    author = input('Введите автора книги: ')
    year = int(input('Введите год написания книги: '))
    book = Book(name, author, year)
    library.add_book(book)
    save(library)
    

def mark_read_book(library, books_list, users_num):
    if 1 <= users_num <= len(books_list):
        if books_list[users_num - 1].read_yet:
            print("\nКнига уже отмечена как прочитанная")
        else:
            library.mark_read(books_list[users_num - 1])
            save(library)
            print("\nКнига успешно отмечана как прочитанная!")
    else:
        print("\nВведено не корректное число")
        

def delete_book(library, books_list, users_num):
    if 1 <= users_num <= len(books_list):
        library.delete_book(books_list[users_num - 1])
        save(library)
        print("\nКнига успешно удалена!")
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
            if not library.books:
                print("\nВ библиотеке пока нет книг")
            else:
                books_list = library.show_list()
                
                for index, book in enumerate(books_list):
                    print(f'\nBook №{index + 1}\n{book}')
                
                try:
                    users_num = int(input("Введите номер книги, которую хотите отметить как прочитанную: "))
                except ValueError:
                    print("\nПожалуйста введите число")
                    continue
                    
                mark_read_book(library, books_list, users_num)
        
        elif user_selection == "5":
            if not library.books:
                print("\nВ библиотеке пока нет книг")
            else:
                books_list = library.show_list()
                            
                for index, book in enumerate(books_list):
                    print(f'\nBook №{index + 1}\n{book}')
                            
                try:
                    users_num = int(input("Введите номер книги, которую хотите удалить: "))
                except ValueError:
                    print("\nПожалуйста введите число")
                    continue
                
                delete_book(library, books_list, users_num)       

        elif user_selection == '0':
            break
        
if __name__ == '__main__':
    main()
    