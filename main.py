while True:
    try:
        height = float(input("\nВведите ваш рост(см): ").replace(",", "."))
        weight = float(input("Введите ваш вес(кг): ").replace(",", "."))
        if not 50 <= height <= 250 and not 20 <= weight <= 250:
            print("Введите корректные данные в см. и кг.")
        elif not 50 <= height <= 250:
            print("Введите рост от 50 до 250см.")
        elif not 20 <= weight <= 250:
            print("Введите вес от 20 до 250кг.")
        else: 
            break                              
    except ValueError:
        print("Нужно ввести число!")


def calculate_bmi(height, weight):
    height = height / 100
    return weight/height**2

def get_category(bmi):
    if bmi < 18.5:
        return "У вас недостаточный вес"
    elif bmi < 25:
        return "У вас нормальный вес"
    elif bmi < 30:
        return "У вас избыточный вес"
    else:
        return "У вас ожирение"

bmi = calculate_bmi(height, weight)
category = get_category(bmi)

print(f"\nВаш ИМТ: {bmi:.2f}, \n{category}")