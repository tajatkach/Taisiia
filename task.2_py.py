def find_common_participants(first_group, second_group, sep=","):
    first_list = first_group.split(sep)
    second_list = second_group.split(sep)
    common = set(first_list).intersection(second_list)
    return sorted(common)


# TODO Напишите функцию find_common_participants


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

print(find_common_participants(participants_first_group, participants_second_group, "|")) # TODO Провеьте работу функции с разделителем отличным от запятой
