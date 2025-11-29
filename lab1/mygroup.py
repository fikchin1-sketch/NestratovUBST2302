groupmates = [
    {
        "name": "Мария",
        "surname": "Иванова",
        "exams": ["Прикладные информационные системы", "Математика", "Структуры и алгоритмы обработки данных"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Алексей",
        "surname": "Петров",
        "exams": ["Операционные системы", "Физика", "Архитектура информационных систем"],
        "marks": [4, 5, 3]
    },
    {
        "name": "Елена",
        "surname": "Сидорова",
        "exams": ["Управление ИТ-проектами", "Структуры и алгоритмы обработки данных", "Философия"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Кузнецов",
        "exams": ["История", "Философия", "Математика"],
        "marks": [3, 4, 4]
    },
    {
        "name": "Анна",
        "surname": "Волкова",
        "exams": ["Прикладные информационные системы", "Архитектура информационных систем", "Управление ИТ-проектами"],
        "marks": [5, 5, 5]
    }
]

def print_students(students):
    """Выводит список студентов в табличном виде"""
    print("Имя".ljust(12), "Фамилия".ljust(12), "Экзамены".ljust(58), "Оценки".ljust(15))
    print("-" * 95)
    for student in students:
        print(
            student["name"].ljust(12),
            student["surname"].ljust(12),
            str(student["exams"]).ljust(58),
            str(student["marks"]).ljust(15)
        )

def filter_by_average(students, threshold):
    """Возвращает список студентов со средним баллом выше порога"""
    filtered = []
    for s in students:
        avg = sum(s["marks"]) / len(s["marks"])
        if avg > threshold:
            filtered.append(s)
    return filtered


if __name__ == "__main__":
    print(" Список всех студентов:")
    print_students(groupmates)

    try:
        threshold = float(input("\nВведите порог среднего балла (например, 4.0): "))
        print(f"\nСтуденты со средним баллом выше {threshold}:")
        result = filter_by_average(groupmates, threshold)
        
        if result:
            print_students(result)
        else:
            print("   Нет студентов, удовлетворяющих условию.")
            
    except ValueError:
        print("❌ Ошибка: введите число, например 4.5")