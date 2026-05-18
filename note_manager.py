import json
import os


FILE_NAME = "notes.json"

def load_notes():
    """Открыть файл и прочитать заметки"""

    if not os.path.exists(FILE_NAME):
        return {}
    
   
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def save_notes(notes):
    """Сохранить словарь с заметками в файл"""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
      
        json.dump(notes, f, ensure_ascii=False, indent=4)

def add_note(title, text):
    """Добавить новую заметку"""
    notes = load_notes()
    
    
    if title in notes:
        return "Ошибка: Заметка с таким названием уже есть!"
    
   
    notes[title] = text
    save_notes(notes)
    return "Заметка успешно создана!"

def update_note(title, text):
    """Изменить текст существующей заметки"""
    notes = load_notes()
    

    notes[title] = text
    save_notes(notes)
    return "Заметка успешно обновлена!"

def delete_note(title):
    """Удалить заметку"""
    notes = load_notes()

    if title not in notes:
        return "Ошибка: Заметка не найдена!"
    
    
    del notes[title]
    save_notes(notes)
    return "Заметка успешно удалена!"