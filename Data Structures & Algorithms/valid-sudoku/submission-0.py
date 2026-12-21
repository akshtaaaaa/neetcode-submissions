class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows =[[0]*9 for i in range(9)]
        cols =[[0]*9 for i in range(9)]
        boxes =[[0]*9 for i in range(9) ]
        print(rows)
        print(cols)
        print(boxes)

        for i in range(9):
            for j in range(9):
                print("i:",i, " j:",j, "element: ", board[i][j])
                element=None
                if board[i][j] == '.':
                    continue
                else:
                    element = int(board[i][j])-1
                #row
                if rows[i][element]==0:
                    rows[i][element]+=1
                elif rows[i][element] >=1:
                    print("ROW DUPLICATE: ", rows[i])
                    return False
                #col
                if cols[j][element]==0:
                    cols[j][element]+=1
                elif cols[j][element]>=1:
                    print("COL DUPLICATE:", cols[j])
                    return False
                #box
                box= 3*(i//3) + (j//3)
                print("box no:", box)
                print("boxes[box][element]:", boxes[box][element])
                if boxes[box][element]==0:
                    boxes[box][element]+=1
                elif boxes[box][element]>=1:
                    print("BOX DUPLICATE:", boxes[box])
                    return False
        print(rows)
        print(cols)
        print(boxes)
        return True

        