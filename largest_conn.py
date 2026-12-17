from collections import deque

print ("Enter the number of rows and columns:")
row, col = map(int, input().split())
print ("Enter the grid:")
grid= [input().replace(" ", "") for _ in range(row)]

connected = [[False]*col for _ in range(row)]
connection = 0
biggest = 0

for r in range(row):
    for c in range(col):
        if grid[r][c] == "1" and not connected[r][c]:
            connection +=1
            connected[r][c] = True
            queue = deque([(r, c)])
            size = 0
            while queue:
                cr,cc = queue.popleft() #current row and column
                size += 1
                for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                    nr,nc = cr + dr, cc + dc #next row and column = current row and column + direction row and column
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == "1" and not connected[nr][nc]:
                        connected[nr][nc] = True
                        queue.append((nr, nc))
            if size > biggest:
                biggest = size
print("Number of connected components:", connection)
print("Biggest connected component size:", biggest)