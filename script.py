import random

board = ["empty", "empty", "empty", "empty", "empty", "empty", "empty", "empty", "empty", "empty", "empty"]

current_player="A"
winner = False
score_A=0
score_B=0
reserve_A=3
reserve_B=3
position_A=[-1,-1,-1]
position_B=[11,11,11]


while winner == False:
    valid_move=False
    print("Current score--- " + str(score_A) + " : " + str(score_B))
    print("")
    print("Current player is " + current_player)
    print("")
    print(board)
    print("")

    roll = random.randint(0,1) + random.randint(0,1) + random.randint(0,1) + random.randint(0,1)
    if roll != 0 :
        print("You rolled a " + str(roll) + "!")
    else:
        print("You rolled a 5!")
        roll = 5
    print("")

    if current_player== "A":

        while valid_move==False:
            fail=0
            for i in position_A:
                if i+roll >11 and i<11:
                    fail=fail+1
                elif board[i-roll]=="B":
                    fail=fail+1
            if fail==3:
                print("You have no legal moves!")
                break
            print("Pieces in reserve: " + str(reserve_A))
            print("")
            position = input("Type the index (0-10) of the piece you want to move\n(or type -1 to move a piece from home) : ")
            print("")
            if position.isnumeric()==True:
                position=int(position)
            elif position=="-1":
                position=int(position)
            if position in position_A :
                if position_A[position_A.index(position)]+roll > 11:
                    print("That's too big of a number, try a different piece.")
                    print("")
                elif position_A[position_A.index(position)]+roll == 11:
                    print("Your piece won!")
                    print("")
                    print("")
                    print("")
                    score_A = score_A + 1
                    board[position]="empty"
                    position_A[position_A.index(position)] = 1000
                    valid_move=True
                    current_player="B"
                    if all(i==1000 for i in position_A):
                        print("A is the winner!")
                        break
                elif board[position_A[position_A.index(position)]+roll] == "B":
                    print("Capture!")
                    print("")
                    print("")
                    print("")
                    if position == -1:
                        reserve_A = reserve_A - 1
                    if position != -1:
                        board[position] = "empty"
                    position_A[position_A.index(position)]=position+roll
                    board[position_A[position_A.index(position+roll)]]="A"
                    position_B[position_B.index(position+roll)] = 11
                    reserve_B=reserve_B+1
                    valid_move=True
                    current_player="B"
                elif board[position_A[position_A.index(position)]+roll] == "A":
                    print("That position is occupied, try again.")
                    print("")
                elif board[position_A[position_A.index(position)]+roll] == "empty":
                    if position == -1:
                        reserve_A = reserve_A - 1
                    if position != -1:
                        board[position] = "empty"
                    board[position_A[position_A.index(position)]+roll]="A"
                    position_A[position_A.index(position)]=position+roll
                    valid_move=True
                    current_player="B"
                    print("")
                    print("")
                    print("")
            else:
                print("There is no piece at that position, try again.")
                print("")
                

    if current_player=="B":
        while valid_move==False:
            fail=0
            for i in position_B:
                if i-roll <-1 and i>-1:
                    fail=fail+1
                elif board[i-roll]=="B":
                    fail=fail+1
            if fail==3:
                print("You have no legal moves!")
                break

            print("Pieces in reserve: " + str(reserve_B))
            print("")
            position = input("Type the index (0-10) of the piece you want to move\n(or type 11 to move a piece from home) : ")
            print("")
            if position.isnumeric()==True:
                position=int(position)          
            if position in position_B :
                if position_B[position_B.index(position)]-roll <-1:
                    print("That's too big of a number, try a different piece.")
                    print("")
                elif position_B[position_B.index(position)]-roll == -1:
                    print("Your piece won!")
                    print("")
                    print("")
                    print("")
                    board[position]="empty"
                    score_B = score_B + 1
                    position_B[position_B.index(position)] = -1000
                    valid_move=True
                    current_player="A"
                    if all(i==-1000 for i in position_B):
                        print("B is the winner!")
                        break
                elif board[position_B[position_B.index(position)]-roll] == "A":
                    print("Capture!")
                    print("")
                    print("")
                    print("")
                    if position == 11:
                        reserve_B=reserve_B-1
                    if position !=11:
                        board[position] = "empty"
                    position_B[position_B.index(position)]=position-roll
                    board[position_B[position_B.index(position-roll)]]="B"
                    position_A[position_A.index(position-roll)] = -1
                    valid_move=True
                    current_player="A"
                    reserve_A=reserve_A+1
                elif board[position_B[position_B.index(position)]-roll] == "B":
                    print("That position is occupied, try again.")
                    print("")
                    print("")
                    print("")
                elif board[position_B[position_B.index(position)]-roll] == "empty":
                    if position==11:
                        reserve_B=reserve_B-1
                    if position!=11:
                        board[position] = "empty"
                    board[position_B[position_B.index(position)]-roll]="B"
                    position_B[position_B.index(position)]=position-roll
                    valid_move=True
                    current_player="A"
                    print("")
                    print("")
                    print("")
            else:
                print("There is no piece at that position, try again.")
                print("")


