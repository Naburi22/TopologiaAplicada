
import ComplejoSimplicial

tetraedro = ComplejoSimplicial.ComplejoSimplicial([(1,2,3,4)])
print("Tetraedro: ", tetraedro,"\n  Betti(0) = ", tetraedro.betti(0), "\n  Betti(1) = ", tetraedro.betti(1), "\n  Betti(2) = ", tetraedro.betti(2), "\n  Betti(3) = ", tetraedro.betti(3))

borde_tetraedro = ComplejoSimplicial.ComplejoSimplicial(tetraedro.n_caras(2))
print("Borde del tetraedro: ", borde_tetraedro, "\n  Betti(0) = ", borde_tetraedro.betti(0), "\n  Betti(1) = ", borde_tetraedro.betti(1), "\n  Betti(2) = ", borde_tetraedro.betti(2))

# Triangulación clásica del toro, ver PDF Ejemplos Homología Simplicial
toro1 = ComplejoSimplicial.ComplejoSimplicial([ (1,2,4), (2,4,5), (2,3,5), (3,5,6), (1,3,6), (1,4,6), (4,5,7), (5,7,8),(5,6,8),(6,8,9), (4,6,9), (4,7,9), (1,7,8), (1,2,8), (2,8,9), (2,3,9), (3,7,9), (1,3,7)])
print("Toro (triangulación clásica): ", toro1, "\n  Betti(0) = ", toro1.betti(0), "\n  Betti(1) = ", toro1.betti(1), "\n  Betti(2) = ", toro1.betti(2))

# Triangulación minimal del toro, ver PDF Clase 5, diapositiva 24
toro2 = ComplejoSimplicial.ComplejoSimplicial([(1,2,3), (1,2,4), (1,3,7), (1,4,5), (1,5,6), (1,6,7), (2,3,6), (2,4,7), (2,5,6), (2,5,7), (3,4,5), (3,4,6), (3,5,7), (4,6,7)])
print("Toro (triangulación minimal): ", toro2, "\n  Betti(0) = ", toro2.betti(0), "\n  Betti(1) = ", toro2.betti(1), "\n  Betti(2) = ", toro2.betti(2))

# TODO: Hallar triangulación de la botella de Klein. Clase 2 diapo 37.
botella_klein = ComplejoSimplicial.ComplejoSimplicial([])

anillo = ComplejoSimplicial.ComplejoSimplicial([(1,2,4), (1,3,6), (1,4,6), (2,3,5), (2,4,5), (3,5,6)])
print("Anillo: ", anillo, "\n  Betti(0) = ", anillo.betti(0), "\n  Betti(1) = ", anillo.betti(1), "\n  Betti(2) = ", anillo.betti(2))

plano_proyectivo = ComplejoSimplicial.ComplejoSimplicial([(1,2,6), (2,3,4), (1,3,4), (1,2,5), (2,3,5), (1,3,6), (2,4,6), (1,4,5), (3,5,6), (4,5,6)])
print("Plano Proyectivo: ", plano_proyectivo, "\n  Betti(0) = ", plano_proyectivo.betti(0), "\n  Betti(1) = ", plano_proyectivo.betti(1), "\n  Betti(2) = ", plano_proyectivo.betti(2))

# TODO: Hallar triangulación del sombrero del asno. Clase 3 diapo 49.
sombrero_asno = ComplejoSimplicial.ComplejoSimplicial([])

# TODO: Hallar triangulación del doble toro. Buscarnos la vida.
doble_toro = ComplejoSimplicial.ComplejoSimplicial([])

# Complejo Simplicial de las diapositivas de clase, ver PDF Clase 7, diapositiva 4.
complejo_clase = ComplejoSimplicial.ComplejoSimplicial([(0,1), (1,2,3,4), (4,5), (5,6), (4,6), (6,7,8), (8,9)])
print("Complejo de clase: ", complejo_clase,"\n  Betti(0) = ", complejo_clase.betti(0), "\n  Betti(1) = ", complejo_clase.betti(1), "\n  Betti(2) = ", complejo_clase.betti(2), "\n  Betti(3) = ", complejo_clase.betti(3))

"""
TODO: Calcular números de Betti de:
        - Algunos alfa complejos
"""