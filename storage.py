import json

DATA_FILE = 'bank_data.json'                                # задаем название файла данных банка

# функция зашрузки данных
def load_data(path=DATA_FILE):
    try:
        with open(path, 'r', encoding= 'utf-8') as f:       # читаем данные (если они есть)
            return json.load(f)
    except FileNotFoundError:                               # если данных нет
        return {'balance': 0, 'history': []}                # возвращаем нудевые значения

# функция сохранения данных
def data_save(balance, history, path=DATA_FILE):
    data = {'balance': balance,                             # созраняем историю банка в data
            'history': history}

    with open(path, 'w', encoding='utf-8') as f:            # записываем data в json
        json.dump(data, f, ensure_ascii=False, indent=2)
