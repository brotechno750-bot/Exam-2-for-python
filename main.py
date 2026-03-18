# 1. Изменяемые и неизменяемые объекты  
#    Mutable and immutable objects 
#    Объектҳои тағйирёбанда ва тағйирнопазир  
# Объясните разницу и приведите основные характеристики.

# mutable- онест ки дар он маӣлумотро иваз карда мешаванд 
# ба  Объектҳои тағйирёбанда дохил мешаванд : лист, эрей

# immutable - онест ки маьлумоте ки дар дохилаш аст тагир намебад  ва вакте ба намуди 
# тағйирнопазир  tuple дохил аст ва бо хамин кавсхо ишора мешавад () ва вакте ки ягон маӣлумотро ивазкардани хастем адреси хамон
# маӣлумотро иваз мекунад

# дар тағйирёбандахо мо метавонем маӣлумотро иваз кунем ва дар тағйирнопазир иваз карда намешавад факат адресашро иваз мекунад хамон маӣлумотро



# 2. Try-except / Try-except / Try-except  
# Опишите принцип обработки ошибок и когда его используют.

# 3. *args и **kwargs / *args and **kwargs / *args ва **kwargs  
# # Объясните, как функции принимают произвольное количество аргументов.
# bo args mo chan namud obektro istifoda mebarem va dar kwargs boshad mo dikshnro istifoda mebarem

# 4. Рекурсия / Recursion / Рекурссия  
# Опишите принцип работы рекурсивной функции и её особенности.

# rek(5)5+(5-1)
# rek(4)4+(4-1)
# rek(3)3+(3-1)
# rek(2)2+(2-1)
# rek(1)1+(1)


# rek(5)5+4+3+2+1
# rek(4)4+3+2+1
# rek(3)3+2+1
# rek(2)2+1
# rek(1)1

# 5. Замыкание (closure) / Closure / Замима (closure)  
# Объясните, как функция может хранить состояние между вызовами.

# ----------------------------------------------------------------------------------------------

# TASKS

# 1. Проверка числа на простоту / Prime Number Check / Санҷиши адад барои простое
# Напишите функцию, которая возвращает True, если число простое, иначе False.
# Write a function that returns True if a number is prime, otherwise False.
# Функсияе нависед, ки агар адад простое бошад True баргардонад, вагарна False.
# Пример / Example / Намуна:
# is_prime(7) -> True
# is_prime(10) -> False

#    def sum(a):
#        if a%2==0 or a%2!=0:
#            return 'True'
#        else:
#            return 'False'
       
#    a=int(input())
#    print(sum(a))    





# 2. Подсчет слов в строке / Count Words in a String / Шумораи калимаҳо дар сатр
# Напишите функцию, которая возвращает количество слов в строке.
# Write a function that returns the number of words in a string.
# Функсияе нависед, ки шумораи калимаҳоро дар сатр баргардонад.
# Пример / Example / Намуна:
# count_words("Python is fun") -> 3

def str(a):
    b=a.split()
    c=b.len()
    print(str(c))
    
       
    
    
        
# a=input()    
# print(str(a))    
    





# 3. Проверка строки на палиндром / Palindrome Check / Санҷиши палиндром
# Создайте функцию, которая возвращает True, если строка читается одинаково слева направо и справа налево.
# Create a function that returns True if a string reads the same forwards and backwards.
# Функсияе созед, ки агар сатр ҳам аз тарафи рост ва ҳам аз тарафи чап яксон хонда шавад True баргардонад.
# Пример / Example / Намуна:
# is_palindrome("level") -> True
# is_palindrome("hello") -> False




# 4. Произведение чисел / Product of Numbers / Ҳасили ададҳо
# Напишите функцию, которая принимает несколько чисел и возвращает их произведение.
# Write a function that takes several numbers and returns their product.
# Функсияе нависед, ки чанд ададро қабул кунад ва ҳосили онҳоро баргардонад.
# Пример / Example / Намуна:
# multiply_numbers(2,3,4) -> 24

# def zrb(d,b,c):
#     return d*b*c
  

# d=int(input())
# b=int(input())
# c=int(input())

# print(zrb(d,b,c))
    





# 5. Рекурсивное вычисление факториала / Recursive Factorial / Ҳисоби рекурсивии факториал
# Напишите функцию для вычисления факториала числа рекурсивно.
# Write a function to calculate the factorial of a number recursively.
# Функсияе нависед, ки факториали ададро рекурсив ҳисоб кунад.
# Пример / Example / Намуна:
# factorial(5) -> 120

# def sum(a):
#     if a==1:
#         return 1
#     else:
#         return a*sum(a-1)

# a=int(input())

# print(sum(a))        




# 6. Рекурсивное суммирование элементов списка / Recursive Sum of List / Ҳисоби рекурсивии ҷамъи рӯйхат
# Создайте функцию, которая возвращает сумму всех элементов списка рекурсивно.
# Create a function that returns the sum of all elements of a list recursively.
# Функсияе созед, ки ҷамъи ҳамаи элементҳои рӯйхатро рекурсив баргардонад.
# Пример / Example / Намуна:
# sum_list([1,2,3,4]) -> 10

# def sum(a):
#     for i in a:
#         print i
        
               
        
        
       
   






# 7. Сумма числовых значений в словаре / Sum Numeric Values in Dictionary / Ҳисоби ададҳо дар луғат
# Напишите функцию, которая принимает словарь и возвращает сумму всех числовых значений, игнорируя нечисловые.
# Write a function that takes a dictionary and returns the sum of all numeric values, ignoring non-numeric ones.
# Функсияе нависед, ки луғатро қабул кунад ва ҷамъи ҳамаи арзишҳои ададиро баргардонад, ғайри ададӣҳоро нодида гирад.
# Пример / Example / Намуна:
# sum_numeric_values({"a": 10, "b": "hello", "c": 5, "d": 3.5}) -> 18.5
# sum_numeric_values({"x": 7, "y": 2, "z": "Python"}) -> 9




# 8. Замыкание для умножения с проверкой числа / Closure for Multiplication with Number Check / Замима барои зарб бо санҷиши адад
# Создайте функцию, которая возвращает другую функцию для умножения переданного значения на фиксированное число. Если переданное значение не число, функция возвращает None.
# Create a function that returns another function that multiplies a given value by a fixed number. If the value is not numeric, return None.
# Функсияе созед, ки функсияи дигарро баргардонад, ки арзиши дода‌شударо бо адади муайян зарб кунад. Агар арзиш ададӣ набошад, None баргардонад.
# Пример / Example / Намуна:
# double = make_multiplier(2)
# double(5) -> 10
# double("text") -> None




# 9. Сложное замыкание с накоплением / Advanced Accumulator Closure / Замимаи пешрафта бо ҷамъкунӣ
# Создайте функцию, которая возвращает другую функцию, добавляющую переданное число к внутреннему счетчику и возвращающую текущее значение счетчика.
# Create a function that returns another function that adds a given number to an internal counter and returns the current counter value.
# Функсияе созед, ки функсияи дигарро баргардонад, ки адади дода-шударо ба ҳисобгари дохилӣ илова кунад ва арзиши ҳозираи ҳисобгарро баргардонад.
# Пример / Example / Намуна:
# count = accumulator()
# count(5) -> 5
# count(3) -> 8
# count(10) -> 18




# 10. Сложное замыкание с безопасной обработкой чисел и статистикой / Advanced Closure with Safe Number Processing and Statistics / Замимаи пешрафта бо коркарди бехатари ададҳо ва омор
# Создайте функцию, которая возвращает другую функцию для обработки списка любых значений. Функция должна: игнорировать нечисловые элементы; для чисел в заданном диапазоне добавлять их в новый список; возвращать словарь со статистикой: valid_numbers — список чисел в диапазоне, sum — сумма этих чисел, count — количество чисел, ignored — количество элементов, которые были отброшены.
# Create a function that returns another function to process a list of any values. The function should: ignore non-numeric elements; include numbers in a specified range in a new list; return a dictionary with statistics: valid_numbers — list of numbers in range, sum — sum of numbers, count — number of numbers, ignored — number of ignored elements.
# Функсияе созед, ки функсияи дигарро барои коркарди рӯйхати ҳар гуна арзишҳо баргардонад. Функсия бояд: элементҳои ғайри ададиро нодида гирад; ададҳои дохили диапазонро ба рӯйхати нав илова кунад; луғат бо омор баргардонад: valid_numbers — рӯйхати ададҳо дар диапазон, sum — ҷамъ, count — шумораи ададҳо, ignored — шумораи элеменҳои нодида гирифташуда.
# Пример / Example / Намуна:

# processor = safe_list_processor(0, 100)

# result = processor([10, "a", 150, 50, -5, 30])
# result = {
#     "valid_numbers": [10, 50, 30],
#     "sum": 90,
#     "count": 3,
#     "ignored": 3
# }

# result2 = processor([200, 300, "hello", None])
# result2 = {
#     "valid_numbers": [],
#     "sum": 0,
#     "count": 0,
#     "ignored": 4
# }













