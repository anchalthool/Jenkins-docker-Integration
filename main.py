import random

def fortuneteller():
    x = random.randint(1,6)
    if x == 1:
        print("Yes")
    elif x==2:
        print("No")
    elif x==3:
        print("This could be possible in future")
    elif x==4:
        print("This is impossible")
    elif x ==5:
        print("Keep Praying")
    elif x==6:
        print("I will do my best to help you")
    
    # print(x)


answer = input("Please write your question which are answerable as yes or no")
fortuneteller()