from collections import deque
import sys

input = sys.stdin.readline

MOD = 10**9 + 7
N, M = map(int, input().split())
G = [[] for _ in range(N)]

for _ in range(M):
  a, b = map(int, input().split())
  a -= 1
  b -= 1
  G[a].append(b)
  G[b].append(a)

dist = [-1] * N
ways = [0] * N

dist[0] = 0
ways[0] = 1
q = deque([0])

while q:
  now = q.popleft()
  for nxt in G[now]:
    if dist[nxt] == -1:
      dist[nxt] = dist[now] + 1
      ways[nxt] = ways[now]
      q.append(nxt)
    elif dist[nxt] == dist[now] + 1:
      ways[nxt] = (ways[nxt] + ways[now]) % MOD

print(ways[N - 1])
