import random

pl1 = 0
pl2 = 0

while True:

    input("Player 1 roll the dice ")
    die1 = random.randint(1, 6)
    print(f"player 1 got {die1}")

    pl1 += die1

    if pl1 > 100:
        pl1 -= die1

    elif pl1 == 5:
        print("ladder from 5 to 15")
        pl1 = 15

    elif pl1 == 17:
        print("ladder from 17 to 21")
        pl1 = 21

    elif pl1 == 24:
        print("ladder from 24 to 34")
        pl1 = 34

    elif pl1 == 48:
        print("ladder from 48 to 79")
        pl1 = 79

    elif pl1 == 81:
        print("ladder from 81 to 98")
        pl1 = 98

    elif pl1 == 95:
        print("snake from 95 to 56")
        pl1 = 56

    elif pl1 == 89:
        print("snake from 89 to 44")
        pl1 = 44

    elif pl1 == 66:
        print("snake from 66 to 33")
        pl1 = 33

    elif pl1 == 32:
        print("snake from 32 to 5")
        pl1 = 5

    print("Player 1 position:", pl1)

    if pl1 == 100:
        print("Player 1 won !!!!!")
        break


    input("Player 2 roll the dice ")
    die2 = random.randint(1, 6)
    print(f"player 2 got {die2}")

    pl2 += die2

    if pl2 > 100:
        pl2 -= die2

    elif pl2 == 5:
        print("ladder from 5 to 15")
        pl2 = 15

    elif pl2 == 17:
        print("ladder from 17 to 21")
        pl2 = 21

    elif pl2 == 24:
        print("ladder from 24 to 34")
        pl2 = 34

    elif pl2 == 48:
        print("ladder from 48 to 79")
        pl2 = 79

    elif pl2 == 81:
        print("ladder from 81 to 98")
        pl2 = 98

    elif pl2 == 95:
        print("snake from 95 to 56")
        pl2 = 56

    elif pl2 == 89:
        print("snake from 89 to 44")
        pl2 = 44

    elif pl2 == 66:
        print("snake from 66 to 33")
        pl2 = 33

    elif pl2 == 32:
        print("snake from 32 to 5")
        pl2 = 5

    print("Player 2 position:", pl2)

    if pl2 == 100:
        print("Player 2 won !!!!!")
        break
 
