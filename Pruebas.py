import ComplejoSimplicial as aurilla

e = aurilla.ComplejoSimplicial([
    (1,)
])
e.insert([(2,)], 1)
e.insert([(3,)], 1)
e.insert([(1, 2)], 2)
e.insert([(1, 3)], 1.5)
e.insert([(2, 3)], 2)
e.insert([(1, 2, 3)], 3)

print(e.get_simplices())
print(e.caras())
print(sorted(e.get_simplices()) == sorted(e.get_simplices()))