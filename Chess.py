# Starting chess board representation
ChessBoard = [ 
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 8 (Black)
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 7
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 6
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 5
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 4
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 3
    ["P", "P", "P", "P", "P", "P", "P", "P"],  # Rank 2
    ["_", "_", "_", "_", "_", "_", "_", "_"],  # Rank 1 (White)
]


for row in ChessBoard:
    print(" ".join(row))



print(ChessBoard[6][0])  # Accessing the top-left corner of the board





