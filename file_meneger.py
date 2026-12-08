import os
import shutil
import sys
from storage import load_data, data_save


def generator(directory='.', want_file=True):
    with os.scandir(directory) as dir:
        for entry in dir:
            selected = entry.is_file() if want_file else entry.is_dir()
            if selected:
                yield entry.name


def save_directory():
    files = []                      # создаем список файлов
    folders = []                    # созадем список папок

    for name in os.listdir('.'):    # получаем содержимое текущей папки в переменную name
        if os.path.isfile(name):    # если содержимое файл
            files.append(name)      # кидаем в список файлов

        elif os.path.isdir(name):   # если это папка
            folders.append(name)    # складываем в список папок

    files.sort()
    folders.sort()

    with open('listdir.txt', 'w', encoding='utf-8') as f:
        f.write(f'files: {", ".join(files)}\n')            # записываем файлы в сторку
        f.write(f'dirs: {", ".join(folders)}\n')            # записываем папки в строку


def decorate(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except FileExistsError:
            print('Такая папка уже существует')
    return wrapper


@decorate
def create_folder(name_fold):
    os.mkdir(name_fold)


while True:
    print('1. Создать папку/файл: ')
    print('2. Удалить папку/файл: ')
    print('3. Копировать папку/файл: ')
    print('4. Просмотор содержимого моей дериктории: ')
    print('5. Просмотреть только папки: ')
    print('6. Посмотреть только файлы: ')
    print('7. Просмотр информации об операционной системе: ')
    print('8. Создатель программы: ')
    print('9. Играть в викторину: ')
    print('10. Мой банковский счет: ')
    print('11. Сохранить содержимое рабойчей директории в файл:')
    print('12. Выход: ')

    choose = input('Выберите пункт: ')

    if choose == '1':
        file = input('Введите название папки: ')
        create_folder(file)

    elif choose == '2':
        delite_file = input('Введите название папки которую хотите удалить: ')
        try:
            os.rmdir(delite_file)
        except FileNotFoundError:
            print(f'Папка с названием: {delite_file} не найдена')
        except OSError:
            print(f'Не удалось удалить папку. Возможно, она не пуста или нет прав.')


    elif choose == '3':
        copy_file_1 = input('Введите путь к файлу или папке: ')
        copy_file_2 = input('Введите новое название: ')
        try:
            if os.path.isfile(copy_file_1):
                shutil.copy(copy_file_1, copy_file_2)
            elif os.path.isdir(copy_file_1):
                shutil.copytree(copy_file_1, copy_file_2)
            else:
                print('источник не найден')
        except FileNotFoundError:
            print(f'нужная папка или путь не найден.')
        except FileExistsError:
            print(f'папка назначения уже существкет')
        except OSError:
            print(f'другая ошибка файловой операции, например недостаточно прав.')

    elif choose == '4':
        print(os.listdir())


    elif choose in ('5', '6'):
        fld_or_file = choose == '6'
        label = 'file' if fld_or_file else 'folder'
        print(label)
        for item in generator(want_file=fld_or_file):
            print(item)


    elif choose == '7':
        print(sys.platform)

    elif choose == '8':
        print('Создатель Saveliy')

    elif choose == '9':
        date = input('Напишите год рождения А.С.Пушкина: ')
        while date != '1799':
            print('Неверно')
            date = input('Попробуйте еще раз: ')

    elif choose == '10':
        f = ''
        data = load_data()              # используем функцию загрузки данных
        score = data['balance']         # берем данные из data
        history = data['history']       # берем данные из data
        while f != '5':

            print('1. Пополнить счет: ')
            print('2. Покупка: ')
            print('3. История покупок: ')
            print('4. Посмотреть баланс: ')
            print('5. Выход: ')
            choose_bank = input('Выберите пункт: ')


            if choose_bank == '1':
                try:
                    deposit = int(input('Введите количество пополнения: '))
                except ValueError:
                    print('Введите число')
                else:
                    if deposit <= 0:
                        print('Сумма пополнения должна быть больше нуля')
                    else:
                        score += deposit
                        data_save(score, history)
            elif choose_bank == '2':
                try:
                    pay = int(input('Введите сумму оплаты: '))
                except ValueError:
                    print('Введите число')
                else:
                    if pay <= 0:
                        print('Сумма покупки должна быть больше нуля')
                    elif pay > score:
                        print('На вашем счиете не достаточно средств')
                    else:
                        by_things = input('Введите название покупки: ')
                        score -= pay
                        history.append({'item': by_things,          # сохроняем словарь данные в переменную
                                       'price': pay})
                        data_save(score, history)                   # записываем обновленные данные в json файл с помощью функции
                        print(f'Покупка успешна! Остаток: {score}')

            elif choose_bank == '4':
                print(score)
            elif choose_bank == '5':
                f += '5'

    elif choose == '11':
        save_directory()
        print(f'Содержимое сохранено!')

    elif choose == '12':
        break






