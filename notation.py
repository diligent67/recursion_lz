def convert_to_base(number, base): # Вводим функцию для перевода числа
    dig = "0123456789ABCDEF" # Символы для систем счисления
    if base < 2 or base > 16: 
        return False # если основание находится вне пределов то выводим False
    if number < 0:
        return "-" + convert_to_base(-number, base) # если число отрицательное добавляем минус и переводим положительное число
    if number < base:
        return dig[number] # проверяем меньше ли число основания системы . если меньше возвращаем соответсвующий символ
    return convert_to_base(number // base, base) + dig[number % base] # переводим число и добавляем остаток
number = int(input("Введите число: ")) # просим ввести число
base = int(input("Введите основание системы счисления: ")) # просимввести основание
print("Результат перевода:", convert_to_base(number, base)) # выводим ответ