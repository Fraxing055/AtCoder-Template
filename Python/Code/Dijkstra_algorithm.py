def dijkstra(graph, start, cost=0):
  
  import heapq
  
  distances = [float('inf')] * len(graph)
  distances[start] = cost

  pq = [(cost, start)]

  while pq:
    current_dist, current_node = heapq.heappop(pq)

    if current_dist > distances[current_node]:
      continue

    for neighbor, weight in graph[current_node]:
      distance = current_dist + weight

      if distance < distances[neighbor]:
        distances[neighbor] = distance
        heapq.heappush(pq, (distance, neighbor))

  return distances
