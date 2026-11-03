import ComplejoSimplicial as aurilla

doble_toro = aurilla.ComplejoSimplicial([
    (1, 2, 4), (1, 3, 7), (1, 4, 5), (1, 5, 6),
    (1, 6, 7), (2, 3, 6), (2, 4, 7), (2, 5, 6),
    (2, 5, 7), (3, 4, 5), (3, 4, 6), (3, 5, 7),
    (4, 6, 7),

    (1, 2, 8), (1, 3, 11), (1, 8, 9), (1, 9, 10),
    (1, 10, 11), (2, 3, 10), (2, 8, 11), (2, 9, 10),
    (2, 9, 11), (3, 8, 9), (3, 8, 10), (3, 9, 11),
    (8, 10, 11),
])

bettis = [doble_toro.betti(i) for i in range(3)]
print(f"Doble Toro: Betti = {bettis}, Euler = {doble_toro.euler()}")