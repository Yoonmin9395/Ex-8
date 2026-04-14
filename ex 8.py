country = {"Южная Корея": "Сеул", "Япония": "Токио", "Китай": "Пекин", "Тайланд": "Бангкок", "Тайвань": "Тайбэй"}
print("Страны и их столицы: ")
for i in country:
    print(i, "-", country[i])
print("")
i = input("Введите страну: ")
if i in country:
    print("Столица: ",country[i])
print("")
print("В алфавитном порядке: ")
for i in sorted(country):
    print(i, "-", country[i])