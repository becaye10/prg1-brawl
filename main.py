import random
import time

while True:

    spelare_hp = 100

    Spelare_namn = input("Vad heter du? ")

    Fiende_val = input("Vill du möta Fiende 1 som är svag eller fiende 2 som är stark? ").lower()

    if Fiende_val == "fiende 2":
        fiende_hp = 150

    elif Fiende_val == "fiende 1":
        fiende_hp = 80
    else:
        fiende_hp = 80

    for countdown in range(1,4):
        time.sleep(0.7)
        print("Game starts in,", countdown)

    time.sleep(0.5)
    print(Spelare_namn ,"Hp =" ,spelare_hp ,"Fiende hp =", fiende_hp)

    while True:
        spelare_hp -= random.randint(1,10)
        fiende_hp -= random.randint(1,10)
        print(Spelare_namn ,"Hp =" ,spelare_hp ,"Fiende hp =", fiende_hp)

        time.sleep(0.3)
        if fiende_hp<=0 and spelare_hp<=0:
             print("Ingen vann")
             break
        elif spelare_hp <= 0:
            print("Fiende vann!")
            break
        elif fiende_hp <= 0:
            print(Spelare_namn,", Du vann!")
            break

        
  
    revansch = input("Vill du köra igen? ").lower()
    if revansch == "ja":
        print("Då kör vi igen")
    else:
        print("okej!")
        break
