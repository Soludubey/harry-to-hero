import random
def game():
    highscore = max
    print("you are playing the game ")
    score = random.randint(1,50)
    print(f"your score: {score}")

    with open("9chapter/highscore.txt") as f:
        highscore = f.read()
    if(highscore != ""):
        highscore = int(highscore)
    else:
        highscore = 0   


    if(score>highscore):
       with open("9chapter/highscore.txt","w") as f:
        f.write(str(score))
    return score

game()