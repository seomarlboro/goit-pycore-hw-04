def parse_input(user_input):
    #Розбирає введений рядок на команду та аргументи. Команда приводиться до нижнього регістру.
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    #Додає новий контакт до словника. Перевіряє, чи передано ім'я та телефон.
    if len(args) != 2:
        return "Invalid command format. Use: add [name] [phone]"
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    #Змінює номер телефону для існуючого контакту. Перевіряє, чи передано ім'я та телефон, і чи існує контакт.
    if len(args) != 2:
        return "Invalid command format. Use: change [name] [new_phone]"
    name, new_phone = args
    if name in contacts:
        contacts[name] = new_phone
        return "Contact updated."
    else:
        return f"Contact '{name}' not found."

def show_phone(args, contacts):
    #Показує номер телефону для вказаного контакту. Перевіряє, чи передано ім'я, і чи існує контакт.
    if len(args) != 1:
        return "Invalid command format. Use: phone [name]"
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return f"Contact '{name}' not found."

def show_all(contacts):
    #Показує всі збережені контакти.
    if not contacts:
        return "No contacts saved yet."
    # Створюємо рядок з усіх контактів
    # .items() повертає пари (ключ, значення)
    contact_list = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(contact_list)

def main():
    #Головна функція, що керує циклом запит-відповідь.
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ").strip()
        
        # Пропускаємо ітерацію, якщо користувач нічого не ввів
        if not user_input:
            continue
            
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        # elif command == "hello":
        elif command in ["hello", "hi", "holla"]:
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()

