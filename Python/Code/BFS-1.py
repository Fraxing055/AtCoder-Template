from collections import deque

R, C = map(int, input().split())
sy, sx = map(int, input().split())
gy, gx = map(int, input().split())

sy -= 1
sx -= 1
gy -= 1
gx -= 1

grid = [input() for _ in range(R)]
dist = [[-1] * C for _ in range(R)]

q = deque([(sy, sx)])
dist[sy][sx] = 0

while q:
    y, x = q.popleft()

    if y == gy and x == gx:
        print(dist[gy][gx])
        break

    for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        ny = y + dy
        nx = x + dx

        if not (0 <= ny <= R and 0 <= nx <= C):
            continue
        if grid[ny][nx] == '#':
            continue
        if dist[ny][nx] != -1:
            continue

        dist[ny][nx] = dist[y][x] + 1
        q.append((ny, nx))
else:
    print(-1)
