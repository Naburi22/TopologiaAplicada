
import ComplejoSimplicial

tetraedro = ComplejoSimplicial.ComplejoSimplicial([(1,2,3,4)])
print("Tetraedro: ", tetraedro,"\n  Betti(0) = ", tetraedro.betti(0), "\n  Betti(1) = ", tetraedro.betti(1), "\n  Betti(2) = ", tetraedro.betti(2), "\n  Betti(3) = ", tetraedro.betti(3))

# ? Asumo que con "borde del tetraedro" se refiere a los triangulos que forman el tetraedro.
borde_tetraedro = ComplejoSimplicial.ComplejoSimplicial(tetraedro.n_caras(2))
print("Borde del tetraedro: ", borde_tetraedro, "\n  Betti(0) = ", borde_tetraedro.betti(0), "\n  Betti(1) = ", borde_tetraedro.betti(1), "\n  Betti(2) = ", borde_tetraedro.betti(2))

"""
TODO: Calcular números de Betti de:
        - Toro (dos triangulaciones: Diapos clase 1: 25, Diapos clase 5: 24. Supongo que son esas dos)
        - Botella de Klein
        - Anillo (Existe ejemplo del anillo cerrado, ¿será ese?)
        - Plano Proyectivo
        - Sombrero del asno
        - Doble toro
        - Complejo de las diapos (Clase 7: 4)
        - Algunos alfa complejos
"""