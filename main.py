import json
import os
import my_module

FILENAME = "MyData.json"

def main():
    try:
        # 1. Читання файлу
        if not os.path.exists(FILENAME):
            raise FileNotFoundError

        with open(FILENAME, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        amount = float(data['amount'])
        term = float(data['term'])
        lang = data.get('lang', 'uk')

        rate, monthly_payment = my_module.calculate_monthly_payment(amount, term)
        
        term_formatted = int(term) if term.is_integer() else term
        amount_formatted = int(amount) if amount.is_integer() else amount
        
        # 2. Формуємо базові тексти для виведення
        text_lang = f"Мова: {lang}"
        text_result1 = f"Сума вкладу {amount_formatted} грн на {term_formatted} рік під {rate}% річних."
        text_result2 = f"Сума щомісячних виплат: {monthly_payment} грн."

        # 3. Виводимо текст, пропустивши його через функцію перекладу
        print(my_module.translate_text(text_lang, lang))
        print(my_module.translate_text(text_result1, lang))
        print(my_module.translate_text(text_result2, lang))

    except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError):
        # При відсутності файлу або некоректних даних просимо ввести нові
        amount_input = input("Введіть суму вкладу (грн): ")
        term_input = input("Введіть строк договору (років): ")
        lang_input = input("Введіть мову інтерфейсу (наприклад: en, pl, de, fr): ").strip().lower()

        new_data = {
            "amount": amount_input,
            "term": term_input,
            "lang": lang_input
        }

        with open(FILENAME, 'w', encoding='utf-8') as f:
            json.dump(new_data, f, ensure_ascii=False, indent=4)
            
        print(f"Дані збережено в файл {FILENAME}")

if __name__ == "__main__":
    main()