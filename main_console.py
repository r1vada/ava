import note_manager

def main():
    while True:
        print("\n--- МЕНЮ ЗАМЕТОК ---")
        print("1 - Показать все заметки")
        print("2 - Создать заметку")
        print("3 - Изменить заметку")
        print("4 - Удалить заметку")
        print("5 - Выйти")
        
        
        choice = input("Выберите действие: ")
        
        
        notes = note_manager.load_notes()
        
        if choice == "1":
            if not notes:
                print("У вас пока нет заметок.")
            else:
                print("\nВаши заметки:")
                for title in notes:
                    print("- " + title)
                    
        elif choice == "2":
            title = input("Введите название заметки: ")
            text = input("Введите текст заметки: ")
            result = note_manager.add_note(title, text)
            print(result)
            
        elif choice == "3":
            title = input("Какую заметку изменить? Введите название: ")
            if title not in notes:
                print("Такой заметки не существует!")
            else:
                print("Старый текст: " + notes[title])
                new_text = input("Введите новый текст: ")
                result = note_manager.update_note(title, new_text)
                print(result)
                
        elif choice == "4":
            title = input("Какую заметку удалить? Введите название: ")
            result = note_manager.delete_note(title)
            print(result)
            
        elif choice == "5":
            print("Пока!")
            break 
            
        else:
            print("Неверный ввод! Напишите цифру от 1 до 5.")


if __name__ == "__main__":
    main()