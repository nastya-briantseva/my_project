from configs import *

def write():
    ord = input("Введите вид недели (Even week - четная, Odd week - нечетная) ")
    name = input("Введите день недели ")
    subj = input("Введите предмет (если необходимо то указать _проф, _база) ")
    file = f"..\\Project\\{ord}\\{name}\\{subj}.txt"
    with open (file, "w", encoding="utf-8") as Readfile:
        inf = input("Введите что задано (начать с Предмет:), если ничего не задано введите Задания нет: ")
        Readfile.write(inf) 

check = 0
while check != "нет":
    check = input("Хотите ввести информацию? да/нет ")
    if check == "да":
        write()
    else:
        break