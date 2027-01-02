class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        for row in range(len(board)):
            seenrows = set()
            for col in range(len(board[row])):
                val = board[row][col] 
                if val == ".":
                    continue
                if val  in seenrows:
                    return False

                seenrows.add(val)

            
        for col in range(len(board)):
            seencols = set()
            for row in range(len(board)):
                val = board[row][col] 
                if val == ".":
                    continue
                if val  in seencols:
                    return False

                seencols.add(val)



        for box_row in range(0,9,3):
            for box_col in range(0,9,3):
                box = set()

                for r in range(box_row,box_row+3):
                    for c in range(box_col,box_col+3):
                        val = board[r][c] 

                
                        if val == ".":
                            continue
                        if val  in box:
                            return False

                        box.add(val)


                

        return True
        