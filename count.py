from collections import deque

print ("Enter the number of rows and columns:")
row, col = map(int, input().split())
print ("Enter the grid:")
grid = [input().replace(" ", "") for _ in range(row)]

for r in range(row):
    for c in range(col):
        if grid[r][c] == 'A':
            start = (r, c)
        # elif grid[r][c] == 'B':
        #     goal = (r, c)

d = [[-1]*col for _ in range(row)]
d[start[0]][start[1]] = 0
queue = deque([start])

count = 0
while queue:
    r,c = queue.popleft()
    count += 1
    print("popped", (r, c), "number", d[r][c])
    print("count", count)
    # if grid[r][c] == 'B':
    #     print(d[r][c])
    #     break
    for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] != '#' and d[nr][nc] == -1:
            d[nr][nc] = d[r][c] + 1
            queue.append((nr, nc))
# else:
#     print(-1)