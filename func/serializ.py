import json

def json_serialization():
    print("=== Сериализация данных в JSON ===")

    data_dict = {}
    print("Введите данные (для завершения введите 'стоп' в качестве ключа):")

    while True:
        key = input("Введите ключ: ")
        if key.lower() == 'стоп':
            break

        value = input("Введите значение: ")

        try:
            if value.lower() == 'true':
                value = True
            elif value.lower() == 'false':
                value = False
            elif '.' in value:
                value = float(value)
            else:
                value = int(value)
        except ValueError:
            pass

        data_dict[key] = value

    if not data_dict:
        return "Нет данных для сериализации"


    json_data = json.dumps(data_dict, ensure_ascii=False, indent=2)

    filename = "data.json"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(json_data)

    return f"Данные успешно сериализованы в JSON и сохранены в файл '{filename}':\n{json_data}"