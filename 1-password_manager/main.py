passwords = []


def add_password():
    service = input('Сервис: ')
    login = input("Логин: ")
    password_input = input('Пароль: ')
    password = {
        "service": service,
        "login": login,
        "password": password_input
    }
    passwords.append(password)


def show_passwords():
    print(passwords)


def delete_password():
    print("1. Удалить пароль по сервису: ")
    print("2. Удалить по логину")
    print("3. Выбрать пароль для удаления ")
    action = int(input("Выберите действие: "))
    show_passwords()

    if action == 1:
        del_to_service = input("Удаление по сервису: ")
        for p in passwords:
            if p["service"] == del_to_service:
                passwords.remove(p)
    if action == 2:
        del_to_login = input("Удаление по логину: ")
        for p in passwords:
            if p["login"] == del_to_login:
                passwords.remove(p)
    if action == 3:
        del_to_password = input("Удаление по паролю: ")
        for p in passwords:
            if p["password"] == del_to_password:
                passwords.remove(p)
    show_passwords()


add_password()
add_password()
delete_password()


def main_menu():
    print("1. Добавить пароль: ")
    print("2. Удалить пароль: ")
    print("3. Отобразить все пароли")
    action = int(input("Выберите действие"))
    if action == 1:
        add_password()
    if action == 2:
        delete_password()
    if action == 3:
        show_passwords()
