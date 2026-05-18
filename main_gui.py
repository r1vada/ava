import sys
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QListWidget, QTextEdit, QPushButton, QMessageBox, QInputDialog
import note_manager

class NotesApp(QWidget):
    def __init__(self):
        super().__init__()
        
       
        self.setWindowTitle("Умные заметки")
        self.resize(500, 350)
        
      
        self.list_widget = QListWidget() 
        self.text_edit = QTextEdit()     
        
        self.btn_create = QPushButton("Создать")
        self.btn_save = QPushButton("Сохранить")
        self.btn_delete = QPushButton("Удалить")
        
       
        left_layout = QVBoxLayout()
        left_layout.addWidget(self.list_widget)
        
        row_buttons = QHBoxLayout()
        row_buttons.addWidget(self.btn_create)
        row_buttons.addWidget(self.btn_delete)
        left_layout.addLayout(row_buttons)
        
      
        right_layout = QVBoxLayout()
        right_layout.addWidget(self.text_edit)
        right_layout.addWidget(self.btn_save)
        
      
        main_layout = QHBoxLayout()
        main_layout.addLayout(left_layout)
        main_layout.addLayout(right_layout)
        self.setLayout(main_layout)
        
      
        self.list_widget.itemClicked.connect(self.show_note)
        self.btn_create.clicked.connect(self.create_note)
        self.btn_save.clicked.connect(self.save_note)
        self.btn_delete.clicked.connect(self.delete_note)
        
    
        self.update_list_on_screen()

    def update_list_on_screen(self):
        """Очищает список на экране и загружает его заново из JSON"""
        self.list_widget.clear()
        self.text_edit.clear()
        
        notes = note_manager.load_notes()
        for title in notes:
            self.list_widget.addItem(title)

    def show_note(self, item):
        """Показывает текст заметки, на которую кликнули"""
        title = item.text()
        notes = note_manager.load_notes()
        self.text_edit.setText(notes[title])

    def create_note(self):
        """Кнопка 'Создать' — открывает окошко для ввода имени"""
        title, ok = QInputDialog.getText(self, "Новая заметка", "Введите название:")
        if ok and title:
            result = note_manager.add_note(title, "")
            QMessageBox.information(self, "Инфо", result)
            self.update_list_on_screen()

    def save_note(self):
        """Кнопка 'Сохранить' — берет текст из поля и записывает в файл"""
        current_item = self.list_widget.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Ошибка", "Сначала выберите заметку из списка!")
            return
            
        title = current_item.text()
        text = self.text_edit.toPlainText()
        result = note_manager.update_note(title, text)
        QMessageBox.information(self, "Успех", result)

    def delete_note(self):
        """Кнопка 'Удалить'"""
        current_item = self.list_widget.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Ошибка", "Сначала выберите заметку!")
            return
            
        title = current_item.text()
        result = note_manager.delete_note(title)
        QMessageBox.information(self, "Удаление", result)
        self.update_list_on_screen()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NotesApp()
    window.show()
    sys.exit(app.exec_())