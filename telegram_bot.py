import telebot
import note_manager


bot = telebot.TeleBot("8438543254:AAEys8nz326llYGy46n-ztKqoQ5UVMRwUI0")

temp_titles = {}

@bot.message_handler(commands=['start', 'help'])
def welcome(message):
    text = ("Привет! Я помогу тебе управлять заметками.\n\n"
            "Команды:\n"
            "/notes - Показать список\n"
            "/open - Читать заметку\n"
            "/add - Создать\n"
            "/edit - Изменить текст\n"
            "/delete - Удалить")
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['notes'])
def show_notes_list(message):
    notes = note_manager.load_notes()
    if not notes:
        bot.send_message(message.chat.id, "Список заметок пуст.")
        return
        
    text = "Твои заметки:\n"
    for title in notes:
        text = text + "- " + title + "\n"
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['open'])
def open_step_1(message):
    bot.send_message(message.chat.id, "Какую заметку открыть? Напиши название:")
    bot.register_next_step_handler(message, open_step_2)

def open_step_2(message):
    title = message.text
    notes = note_manager.load_notes()
    if title in notes:
        bot.send_message(message.chat.id, "Текст заметки:\n\n" + notes[title])
    else:
        bot.send_message(message.chat.id, "Заметка с таким названием не найдена.")


@bot.message_handler(commands=['add'])
def add_step_1(message):
    bot.send_message(message.chat.id, "Введите название для новой заметки:")
    bot.register_next_step_handler(message, add_step_2)

def add_step_2(message):
    title = message.text
    notes = note_manager.load_notes()
    
    if title in notes:
        bot.send_message(message.chat.id, "Такая заметка уже есть! Придумайте другое название.")
        return
        

    temp_titles[message.chat.id] = title
    bot.send_message(message.chat.id, "Теперь напишите текст для заметки:")
    bot.register_next_step_handler(message, add_step_3)

def add_step_3(message):
    text = message.text
    title = temp_titles[message.chat.id]
    
    result = note_manager.add_note(title, text)
    bot.send_message(message.chat.id, result)


@bot.message_handler(commands=['edit'])
def edit_step_1(message):
    bot.send_message(message.chat.id, "Какую заметку вы хотите изменить? Напишите название:")
    bot.register_next_step_handler(message, edit_step_2)

def edit_step_2(message):
    title = message.text
    notes = note_manager.load_notes()
    
    if title not in notes:
        bot.send_message(message.chat.id, "Такой заметки нет.")
        return
        
    temp_titles[message.chat.id] = title
    bot.send_message(message.chat.id, "Старый текст:\n" + notes[title] + "\n\nНапишите НОВЫЙ текст:")
    bot.register_next_step_handler(message, edit_step_3)

def edit_step_3(message):
    text = message.text
    title = temp_titles[message.chat.id]
    
    result = note_manager.update_note(title, text)
    bot.send_message(message.chat.id, result)

@bot.message_handler(commands=['delete'])
def delete_step_1(message):
    bot.send_message(message.chat.id, "Какую заметку удалить? Напишите название:")
    bot.register_next_step_handler(message, delete_step_2)

def delete_step_2(message):
    title = message.text
    result = note_manager.delete_note(title)
    bot.send_message(message.chat.id, result)

if __name__ == "__main__":
    print("Бот успешно запущен и готов к работе")
    bot.infinity_polling()