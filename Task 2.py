# TODO Напишите функцию find_common_participants
def find_common_participants(GR1, GR2, Razd=','): # Функция принимает две строки, в которых перечислены участники, а также аргумент, отвечающий за разделитель, который записан запятой
    S1 = GR1.split(Razd) # Преобразуем строки в списки
    S2 = GR2.split(Razd) # Преобразуем строки в списки
    SET = set(S1) & set(S2)  # Преобразуем списки в множество, где пересекаются списки
    common_list = list(SET) # Преобразуем множество в список
    common_list.sort()  # Сортируем в алфавитном порядке
    return common_list  # Возвращаем полученный список

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"


# TODO Провеьте работу функции с разделителем отличным от запятой
result = find_common_participants(participants_first_group, participants_second_group, '//')
print(f"Общие участники: {result}")