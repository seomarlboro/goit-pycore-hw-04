def get_cats_info(path: str) -> list:
    cats_info = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                # Ігноруємо порожні рядки
                if not line.strip():
                    continue
                
                try:
                    # Розділяємо рядок на компоненти
                    cat_id, name, age = line.strip().split(',')
                    # Створюємо словник та додаємо його до списку
                    cats_info.append({
                        "id": cat_id,
                        "name": name,
                        "age": age
                    })
                except ValueError:
                    # Цей блок спрацює, якщо в рядку не рівно три елементи, розділених комою.
                    print(f"Wtong row '{line.strip()}'")

        return cats_info

    except FileNotFoundError:
        print(f"File '{path}' not found")
        return []


# print(get_cats_info('cats.txt'))

cats_information = get_cats_info("cats.txt")
for cat in cats_information:
    print(cat)