# Tic tac toe game

import numpy as np

board = np.zeros((3,3),dtype=int)

def CheckWin(board):
    if 3 in np.sum(board,axis=1) or 3 in np.sum(board,axis=0):
        return "X"
    if -3 in np.sum(board,axis=1)  or -3 in np.sum(board,axis=0) :
        return "O"
    if  np.trace(board) == 3  or np.trace(np.fliplr(board)) ==  3:
        return "X"
    if  np.trace(board) == -3 or np.trace(np.fliplr(board)) == -3:
        return "O"
    if np.all(board != 0):
        return "Tie"
    return None

def PrintBoard(board):
    symbol = {0:" ",1:'X', -1:'O'}
    print()
    for r in range(3):
        row = " | ".join(symbol[i] for i in board[r])
        print(" " + row)
        if r < 2:
            print("---+---+---")
    print()

PrintBoard(board)
Turn = 1
player = {1:"X",-1:"O"}
while True:
    print(f"Player {player[Turn]}'s turn")
    row = int(input("Enter row (0,1,2): "))
    col = int(input("Enter column (0,1,2): "))
    try:
        board[row][col] = Turn
        PrintBoard(board)
        Turn *= -1
        if CheckWin(board) == "X":
            print("Player X wins!")
            break
        if CheckWin(board) == "O":
            print("Player O wins!")
            break
        if CheckWin(board) == "Tie":
            print("Tie!")
            break
    except Exception as e:
        print("Invalid move. Try again."+e)
        continue

