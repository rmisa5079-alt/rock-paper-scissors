#22.11.26
import random
count = 0
for number in range(10):
    player = int(input("Сделайте ход - 1 камень, 2 - ножницы,3 - бумага:"))
    print(type(player))
    print(player)
    if player == 1:
        print("Ваш ход - камень")
    elif player == 2:
        print("Ваш ход - ножницы")
    elif player == 3:
        print("Ваш ход - бумага")
    comp =random.randint(1, 3)
    if comp == 1:
        print("Ход компьютера - камень")
    elif comp == 2:
        print("Ход компьютера - ножницы")
    elif comp == 3:
        print("Ход компьютера - бумага")

    if comp == player:
        print("Ничья")
    elif comp == 1 and player == 2:
        print("Победил компьютер")
    elif comp == 2 and player == 3:
        print("Победид компьютер")
    elif comp == 3 and player == 1:
        print("Победил компьютер")
    elif comp == 2 and player == 1:
        print("Победил игрок")
        count += 1
    elif comp == 3 and player == 2:
        print("Победил игрок")
        count += 1
    elif comp == 1 and player == 3:
        print("Победил игрок")
        count += 1
    print("Количество побед:" , count)
    if count == 3:
        break