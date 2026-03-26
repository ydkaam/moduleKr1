from deep_translator import GoogleTranslator

def calculate_monthly_payment(amount, years):
    """
    Розраховує відсоткову ставку та щомісячну виплату.
    """
    if 0.5 <= years < 1.0:
        rate = 6  
    elif years >= 1.0:
        rate = 8  
    else:
        rate = 0  
        
    annual_interest = amount * (rate / 100)
    monthly_payment = annual_interest / 12
    return rate, int(monthly_payment)

def translate_text(text, target_lang):
    """
    Перекладає текст заданою мовою.
    Якщо мову вказано некоректно, використовує українську.
    """
    try:
        # Намагаємося перекласти вказаною мовою (наприклад 'en', 'pl', 'fr')
        return GoogleTranslator(source='auto', target=target_lang).translate(text)
    except Exception:
        # Якщо сталася помилка (користувач ввів абракадабру замість коду мови),
        # спрацьовує правило завдання: використовуємо українську ('uk')
        return GoogleTranslator(source='auto', target='uk').translate(text)