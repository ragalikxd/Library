import json
from pathlib import Path

from library import Book, Library

#Добавить проверку на существование json файла и если его нет то создать!
def initialize_storage():
    
    file_path = Path("storage.json")
      
    if not file_path.is_file():
        
        json_skeleton = {
            "test": 1
            }
        
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(json_skeleton, file, ensure_ascii=False, indent=4)


def save(data):
    with open("storage.json", 'w', encoding='utf-8') as file:
        json.dump(Library.to_dict(), file, indent=4, ensure_ascii=False)


def load_data():
    with open("storage.json", 'r', encoding='utf-8') as file:
        data = json.load(file)
    return Library.from_dict(data)


#Прописать функциб создания библиотеки и книги
#создать библиотеку функция 

def create_a_book():
    name = input('Введите название книги: ')
    author = input('Введите автора книги: ')
    year = int(input('Введите год написания книги: '))
    book = Book(name, author, year)
    save(book)


def main_menu():
    print('\n==== LIBRARY ====\n')
    print('1. Добвить книгу')
    print('2. Показать Книгу')
    print('3. Найти книгу')
    print('4. Отметить книгу прочитанной')
    print('5. Удалить книгу')
    print('0. Выход')


def main():
    
    initialize_storage()

    data = load_data()
    
    
    while True:
        main_menu()
        user_selection = input("\nВыберете пункт меню: ")
        
        if user_selection == '1':
            create_a_book()
        
        elif user_selection == '0':
            break
        
if __name__ == '__main__':
    main()
    