import heapq

tareas = [1, 4, 3, 9, 5]
print(tareas[0])

tareas[3] = 0
print(tareas[0])
print(heapq.heappop(tareas))
