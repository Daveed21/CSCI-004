# Starting chess board representation
ChessBoard = [ 
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 0"],  # Rank 8 (Black)
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 1"],  # Rank 7
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 2"],  # Rank 6
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 3"],  # Rank 5
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 4"],  # Rank 4
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 5"],  # Rank 3
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 6"],  # Rank 2
    ["_", "_", "_", "_", "_", "_", "_", "_", "Row 7"],  # Rank 1 (White)
]

Row = 6
Col = 0

ChessBoard[Row][Col] = "P"

#print the chessboard at the start
for row in ChessBoard:
    print(" ".join(row))

counting = 0
while counting < 6:

    ChessBoard[Row-1][Col] = "P"
    counting += 1
    Row -= 1
    #Printing of the chessboard and looking nice
    for row in ChessBoard:
        print(" ".join(row))
    #added blank print for spacing clarity
    print()

#Proceed to next column and change value to kings
while counting < 6:

    ChessBoard[Row+1][Col+1] = "K"
    counting += 1
    Row += 1

    #Printing of the chessboard and looking nice
    for row in ChessBoard:
        print(" ".join(row))
    #added blank print for spacing clarity
    print()
        













"""
for row in ChessBoard:
    print(" ".join(row))


for _ in range(6):

    for Row in ChessBoard:
        print(" ".join(row))

    ChessBoard[Row][col] == 'P'
    row -= 1
    ChessBoard[ChessRow][col] = "P"


    
"""

print(ChessBoard[6][0])  # Print commmand to check spot location



