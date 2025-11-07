from collections import UserDict


# === Класи моделі даних ===

class Field:
    """Базовий клас для полів запису."""
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Клас для зберігання імені контакту (обов’язкове поле)."""
    pass


class Phone(Field):
    """Клас для зберігання номера телефону з валідацією."""
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Номер телефону має містити рівно 10 цифр.")
        super().__init__(value)

    @staticmethod
    def validate(value):
        return value.isdigit() and len(value) == 10


class Record:
    """Клас для зберігання одного запису (контакту)."""
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """Додає телефон до списку."""
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        """Видаляє телефон зі списку."""
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return True
        return False

    def edit_phone(self, old_phone, new_phone):
        """Редагує існуючий телефон."""
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return True
        return False

    def find_phone(self, phone):
        """Шукає телефон у записі."""
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones) if self.phones else "немає номерів"
        return f"{self.name.value}: {phones_str}"


class AddressBook(UserDict):
    """Клас для зберігання та управління контактами."""
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return True
        return False


# === Допоміжні функції ===

def input_error(func):
    
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            print("Контакт не знайдено.")
        except ValueError as e:
            print(f"{e}")
        except IndexError:
            print("Недостатньо аргументів.")
        except Exception as e:
            print(f"Помилка: {e}")
    return wrapper


def parse_input(user_input):
    
    parts = user_input.strip().split()
    return (parts[0].lower(), parts[1:]) if parts else ("", [])


# === Команди бота ===


def add_contact(args, book):
    name, phone = args[0], args[1]
    record = book.find(name)
    if record:
        record.add_phone(phone)
        print("Додано новий номер до існуючого контакту.")
    else:
        new_record = Record(name)
        new_record.add_phone(phone)
        book.add_record(new_record)
        print("Контакт створено.")



def change_contact(args, book):
    name, old_phone, new_phone = args[0], args[1], args[2]
    record = book.find(name)
    if not record:
        raise KeyError
    if record.edit_phone(old_phone, new_phone):
        print("Номер оновлено.")
    else:
        print("Вказаний старий номер не знайдено.")



def show_phone(args, book):
    name = args[0]
    record = book.find(name)
    if not record:
        raise KeyError
    print(record)



def delete_contact(args, book):
    name = args[0]
    if book.delete(name):
        print("Контакт видалено.")
    else:
        raise KeyError


def show_all(book):
    if not book.data:
        print("Контактів немає.")
    else:
        print("Усі контакти:")
        for record in book.data.values():
            print(record)


# === Основна логіка ===

def main():
    book = AddressBook()
    print("Вітаю! Я твій консольний помічник.")
    print("Команди: hello, add, change, phone, all, delete, exit")

    while True:
        user_input = input("\nВведіть команду: ")
        command, args = parse_input(user_input)

        if command == "hello":
            print("How can I help you?")
        elif command == "add":
            add_contact(args, book)
        elif command == "change":
            change_contact(args, book)
        elif command == "phone":
            show_phone(args, book)
        elif command == "delete":
            delete_contact(args, book)
        elif command == "all":
            show_all(book)
        elif command in ["exit", "close"]:
            print("До побачення!")
            break
        else:
            print("Невідома команда.")


if __name__ == "__main__":
    main()

