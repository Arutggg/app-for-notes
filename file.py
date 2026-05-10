import os

def build_note(note_text, note_name):
    with open(f"{note_name}.txt", "w", encoding="utf-8") as file:
        file.write(note_text)
    print(f"Заметка {note_name} создана.")

def create_note():
    note_name = input("Введите название заметки: ")
    note_text = input("Введите текст заметки: ")
    build_note(note_text, note_name)



def read_note():
    note_name = input("Введите название заметки: ")
    filename = f"{note_name}.txt"
 
    if os.path.isfile(filename):
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
        print("Содержимое заметки:")
        print(content)
    else:
        print("Заметка не найдена")
 
 
def edit_note():
    note_name = input("Введите название заметки: ")
    filename = f"{note_name}.txt"
 
    if os.path.isfile(filename):
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
        print("Текущее содержимое заметки:")
        print(content)
 
        new_text = input("Введите новый текст заметки: ")
 
        with open(filename, "w", encoding="utf-8") as file:
            file.write(new_text)
        print("Заметка обновлена!")
    else:
        print("Заметка не найдена")


def build_note(note_text, note_name):
    try:
        with open(f"{note_name}.txt", "w", encoding="utf-8") as file:
            file.write(note_text)
        print(f"Заметка {note_name} создана.")
    except Exception as e:
        print(f"Ошибка при создании заметки: {e}")
 
 
def create_note():
    try:
        note_name = input("Введите название заметки: ")
        note_text = input("Введите текст заметки: ")
        build_note(note_text, note_name)
    except Exception as e:
        print(f"Ошибка: {e}")
 
 
def read_note():
    try:
        note_name = input("Введите название заметки: ")
        filename = f"{note_name}.txt"
        if os.path.isfile(filename):
            with open(filename, "r", encoding="utf-8") as file:
                content = file.read()
            print("Содержимое заметки:")
            print(content)
        else:
            print("Заметка не найдена")
    except Exception as e:
        print(f"Ошибка при чтении заметки: {e}")
 
 
def edit_note():
    try:
        note_name = input("Введите название заметки: ")
        filename = f"{note_name}.txt"
        if os.path.isfile(filename):
            with open(filename, "r", encoding="utf-8") as file:
                content = file.read()
            print("Текущее содержимое заметки:")
            print(content)
            new_text = input("Введите новый текст заметки: ")
            with open(filename, "w", encoding="utf-8") as file:
                file.write(new_text)
            print("Заметка обновлена!")
        else:
            print("Заметка не найдена")
    except Exception as e:
        print(f"Ошибка при редактировании заметки: {e}")
 
 
def delete_note():
    try:
        note_name = input("Введите название заметки: ")
        filename = f"{note_name}.txt"
        if os.path.isfile(filename):
            os.remove(filename)
            print(f"Заметка {note_name} удалена.")
        else:
            print("Заметка не найдена")
    except Exception as e:
        print(f"Ошибка при удалении заметки: {e}")
 
 
def display_notes():
    try:
        notes = [note for note in os.listdir() if note.endswith(".txt")]
        if not notes:
            print("Заметок нет")
            return
        notes = sorted(notes, key=lambda note: len(note))
        print("Все заметки (от короткой к длинной):")
        for note in notes:
            print(f"  - {note[:-4]}")
    except Exception as e:
        print(f"Ошибка при отображении заметок: {e}")
 
 
def display_sorted_notes():
    try:
        notes = [note for note in os.listdir() if note.endswith(".txt")]
        if not notes:
            print("Заметок нет")
            return
        notes = sorted(notes, key=lambda note: len(note), reverse=True)
        print("Все заметки (от длинной к короткой):")
        for note in notes:
            print(f"  - {note[:-4]}")
    except Exception as e:
        print(f"Ошибка при отображении заметок: {e}")
 
 
def main():
    while True:
        try:
            print("\n=== Менеджер заметок ===")
            print("1. Создать заметку")
            print("2. Прочитать заметку")
            print("3. Редактировать заметку")
            print("4. Удалить заметку")
            print("5. Показать все заметки (короткие → длинные)")
            print("6. Показать все заметки (длинные → короткие)")
            print("0. Выйти")
 
            choice = input("\nВыберите действие: ")
 
            if choice == "1":
                create_note()
            elif choice == "2":
                read_note()
            elif choice == "3":
                edit_note()
            elif choice == "4":
                delete_note()
            elif choice == "5":
                display_notes()
            elif choice == "6":
                display_sorted_notes()
            elif choice == "0":
                print("До свидания!")
                break
            else:
                print("Неверный выбор. Попробуйте снова.")
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
 
 
if __name__ == "__main__":
    main()