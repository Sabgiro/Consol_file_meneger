import os
import shutil
import sys

def generate(directory='.', file=True):
    with os.scandir(directory) as dir:
        for entry in dir:
            selected = entry.is_file() if file else entry.is_dir()
        if selected:
            yield entry.name()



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
    print('11. Выход: ')

    choose = input('Выберите пункт: ')

    if choose == '1':
        file = input('Введите название папки: ')
        os.mkdir(file)

    elif choose == '2':
        delite_file = input('Введите название папки которую хотите удалить: ')
        os.rmdir(delite_file)

    elif choose == '3':
        copy_file_1 = input('Введите название файла который хотите скопировать: ')
        copy_file_2 = input('Введите новое название: ')
        shutil.copytree(copy_file_1, copy_file_2)

    elif choose == '4':
        print(os.listdir())

    elif choose in ('5', '6'):
        file = choose == '6'
        for name in generate(file=file):
            print(name)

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
        score = 0
        history = []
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
                    print(f'Вы ввели: {deposit}')
                    score += deposit

            elif choose_bank == '2':
                try:
                    pay = int(input('Введите сумму оплаты: '))
                except ValueError:
                    print('Введите число')
                else:
                    print(f'Сумма оплаты: {pay}')
                    if pay <= score:
                        by_things = input('Введите название покупки: ')
                        print(f'{score - pay}')
                        history =+ pay, by_things
                    elif pay > score:
                        print('На вашем счете недостаточно средств')
            elif choose_bank == '3':
                print(history)
            elif choose_bank == '4':
                print(score)
            elif choose_bank == '5':
                f += '5'

    elif choose == '11':
        break







