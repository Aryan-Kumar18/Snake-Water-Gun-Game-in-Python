import random
computer = random.choice([-1,0,1])
y = input("Enter your choice: ")
ydict = {"s" : 1 , "w" : -1, "g" : 0}
rd = {1 : "Snake" , -1 : "Water" , 0 : "Gun"}
yc = ydict[y]

print(f"You chose {rd[yc]} \nComputer chose {rd[computer]}")

if (computer == yc):
    print("Its a draw")
else:
    if(computer == -1 and yc == 1):
        print("You Win!")
    elif (computer == -1 and yc == 0):
        print("You Loose!")
    elif (computer == 1 and yc == 0):
            print("You Win!")
    elif (computer == 1 and yc == -1):
            print("You Loose!")
    elif (computer == 0 and yc == 1):
            print("You Loose!")
    elif (computer == 0 and yc == -1):
            print("You Win!")
    else:
          print("Something went wrong!")
    