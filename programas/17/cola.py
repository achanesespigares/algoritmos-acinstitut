from collections import deque

cola = deque(["Ana", "Luis"])
cola.append("Marta")
print("pasa", cola.popleft())
cola.append("Pau")
while cola:
    print("pasa", cola.popleft())
