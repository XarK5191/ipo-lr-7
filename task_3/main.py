#2 Вариант Попов

import json

print("start code ...")

with open("data.json", 'r', encoding='utf-8') as file:
    data = json.load(file)

while True:
    print('=' * 25)
    print("1. Вывести все записи")
    print("2. Вывести запись по полю")
    print("3. Добавить запись")
    print("4. Удалить запись по полю")
    print("5. Выйти из программы")
    print('=' * 25)

    choice = int(input("Выберите пункт: "))
    op_with_writes = 0

    if choice == 1:
        print("Все записи: ")
        print('=' * 25)
        for item in data:
            print(f"Номер: {item.get('id')}")
            print(f"Название: {item.get('name')}")
            print(f"Латинское название: {item.get('latin_name')}")
            print("Находиться в красной книге: ", end='')
            if item.get('is_red_book_flower'):
                print("Да")
            else:
                print("Нет")
            print(f"Цена: {item.get('price')}")
            print('=' * 25)

    elif choice == 2:
        find_id = int(input("Введите нужный ID: "))
        id_found = False
        for item in data:
            if item.get('id') == find_id:
                print('=' * 25)
                print(f"Номер: {item.get('id')}")
                print(f"Название: {item.get('name')}")
                print(f"Латинское название: {item.get('latin_name')}")
                print("Находиться в красной книге: ", end='')
                if item.get('is_red_book_flower'):
                    print("Да")
                else:
                    print("Нет")
                print(f"Цена: {item.get('price')}")
                print('=' * 25)
                id_found = True
                
        if id_found == False:
            print("Цветка с таким ID не найдено.")
    
    elif choice == 3:
        new_id = int(input("Введите ID для нового цветка: "))
        is_id_exists = False
        for item in data:
            if item.get('id') == new_id:
                is_id_exists = True
                break
        if is_id_exists:
            print("Цветок с таким ID уже существует!")
            break
        else:
            print('=' * 25)
            print("Введите данные для нового цветка:")
            new_name = input("Название: ")
            new_latin_name = input("Латинское название: ")
            is_in_red_book = input("Цветок находиться в красной книге?(Y/N): ")
            if is_in_red_book == 'Y':
                new_red_book = True
            elif is_in_red_book == 'N':
                new_red_book = False
            new_price = input("Цена: ")
            new_flower = {
                "id": new_id,
                "name": new_name,
                "latin_name": new_latin_name,
                "is_red_book_flower": new_red_book,
                "price": new_price
            }
            data.append(new_flower)
            with open("data.json", 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii = False)
            print("Запись успешно добавлена!")
            print('=' * 25)
            op_with_writes+=1

    elif choice == 4:
        delete_id = int(input("Введите ID для удаления: "))
        id_found = False

        for i, item in enumerate(data):
            if item.get('id') == delete_id:
                id_found = True
                print("Запись успешно найдена: ")
                print('=' * 25)
                print(f"Номер: {item.get('id')}")
                print(f"Название: {item.get('name')}")
                print(f"Латинское название: {item.get('latin_name')}")
                print("Находиться в красной книге: ", end='')
                if item.get('is_red_book_flower'):
                    print("Да")
                else:
                    print("Нет")
                print(f"Цена: {item.get('price')}")
                print('=' * 25)
            
                confirm = input("Вы уверены что хотите удалить данную запись?(Y/N): ")
                if confirm.upper() == 'Y':
                    print("Удаляю запись...")
                    del data[i]
                
                    with open('data.json', 'w', encoding='utf-8') as file:
                        json.dump(data, file, ensure_ascii=False)
                    print("Запись успешно удалена!")
                    op_with_writes += 1
                elif confirm.upper() == 'N':
                    print("Удаление отменено.")
                else:
                    print("Неверная команда!")
                break
    
        if not id_found:
            print("Цветка с таким ID не найдено.")

    elif choice == 5:
        print("Кол-во операций с записями: ", op_with_writes)
        break

    else:
        print("Неверная команда!")

print("end code ...")