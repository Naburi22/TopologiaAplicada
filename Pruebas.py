import numpy as np

import AlfaComplejo as ac

# tetraedro = cs.ComplejoSimplicial([(1,2,3,4)])

# borde_tetraedro = cs.ComplejoSimplicial(tetraedro.n_caras(2))

# # Triangulación clásica del toro, ver PDF Ejemplos Homología Simplicial
# toro1 = cs.ComplejoSimplicial([ (1,2,4), (2,4,5), (2,3,5), (3,5,6), (1,3,6), (1,4,6), (4,5,7), (5,7,8),(5,6,8),(6,8,9), (4,6,9), (4,7,9), (1,7,8), (1,2,8), (2,8,9), (2,3,9), (3,7,9), (1,3,7)])

# # Triangulación minimal del toro, ver PDF Clase 5, diapositiva 24
# toro2 = cs.ComplejoSimplicial([(1,2,3), (1,2,4), (1,3,7), (1,4,5), (1,5,6), (1,6,7), (2,3,6), (2,4,7), (2,5,6), (2,5,7), (3,4,5), (3,4,6), (3,5,7), (4,6,7)])

# botella_klein = cs.ComplejoSimplicial([(1,2,5), (1,2,6), (1,3,5), (1,3,8), (1,4,6), (1,4,8), (2,3,7), (2,3,9), (2,6,7), (2,5,9), (3,5,7), (3,8,9), (4,5,6), (4,5,7), (4,5,9), (4,7,8), (6,7,8), (6,8,9)])

# anillo = cs.ComplejoSimplicial([(1,2,4), (1,3,6), (1,4,6), (2,3,5), (2,4,5), (3,5,6)])

# plano_proyectivo = cs.ComplejoSimplicial([(1,2,6), (2,3,4), (1,3,4), (1,2,5), (2,3,5), (1,3,6), (2,4,6), (1,4,5), (3,5,6), (4,5,6)])

# sombrero_asno = cs.ComplejoSimplicial([(0,1,3), (0,1,4), (0,1,7), (0,2,5), (0,2,6), (0,2,7), (0,3,4), (0,5,6), (1,2,4), (1,2,5), (1,2,6), (1,3,5), (1,6,7), (2,4,7), (3,4,6), (3,5,6), (4,6,7)])

# # Suma conexa de dos toros (triangulación minimal), unidos por la cara (1,2,3).
# doble_toro = cs.ComplejoSimplicial([
# (1, 2, 4), (1, 3, 7), (1, 4, 5), (1, 5, 6), (1, 6, 7), (2, 3, 6), (2, 4, 7), (2, 5, 6), (2, 5, 7), (3, 4, 5), (3, 4, 6), (3, 5, 7), (4, 6, 7),

# (1, 2, 8), (1, 3, 11), (1, 8, 9), (1, 9, 10), (1, 10, 11), (2, 3, 10), (2, 8, 11), (2, 9, 10), (2, 9, 11), (3, 8, 9), (3, 8, 10), (3, 9, 11), (8, 10, 11)
# ])

# # Complejo Simplicial de las diapositivas de clase, ver PDF Clase 7, diapositiva 4.
# complejo_clase = cs.ComplejoSimplicial([(0,1), (1,2,3,4), (4,5), (5,6), (4,6), (6,7,8), (8,9)])

# ejemplos = [
#         ("Tetraedro", tetraedro, 3),
#         ("Borde del tetraedro", borde_tetraedro, 2),
#         ("Toro (triangulación clásica)", toro1, 2),
#         ("Toro (triangulación minimal)", toro2, 2),
#         ("Botella de Klein", botella_klein, 2),
#         ("Anillo", anillo, 2),
#         ("Plano proyectivo", plano_proyectivo, 2),
#         ("Sombrero del asno", sombrero_asno, 2),
#         ("Doble toro", doble_toro, 2),
#         ("Complejo de clase", complejo_clase, 3),
# ]

# for nombre, complejo, dimension_max in ejemplos:
#         bettis = [complejo.betti(i) for i in range(dimension_max + 1)]
#         euler = complejo.euler()
#         print(f"{nombre}: Betti = {bettis}, Euler = {euler}")

# TODO: Calcular números de Betti de algunos alfa complejos.


def circulo_relleno(n_puntos, radio=1.0, centro=(0.0, 0.0), ruido=0.01, semilla=None):
    """Puntos repartidos uniformemente dentro de un círculo, más ruido gaussiano.

    Devuelve un array de forma (n_puntos, 2): cada fila es un punto (x, y).
    """
    rng = np.random.default_rng(semilla)  # generador de números aleatorios

    # Ángulo aleatorio entre 0 y 2π para cada punto
    angulo = rng.uniform(0, 2 * np.pi, n_puntos)

    # Distancia al centro. La raíz cuadrada evita que los puntos se
    # amontonen en el centro (así el reparto es realmente uniforme).
    r = radio * np.sqrt(rng.uniform(0, 1, n_puntos))

    # Paso de coordenadas polares (r, ángulo) a cartesianas (x, y)
    x = centro[0] + r * np.cos(angulo)
    y = centro[1] + r * np.sin(angulo)
    puntos = np.column_stack((x, y))

    # Ruido gaussiano: desplaza cada coordenada un poquito al azar
    puntos += rng.normal(0, ruido, puntos.shape)
    return puntos


def flor(n_petalos, n_puntos, radio=1.0, centro=(0.0, 0.0), ruido=0.02, semilla=None):
    """Puntos sobre el contorno de una flor de n pétalos, más ruido gaussiano.

    Usa la curva polar r = radio * |cos(n * ángulo / 2)|, que dibuja
    exactamente n pétalos para cualquier n.
    """
    rng = np.random.default_rng(semilla)

    angulo = rng.uniform(0, 2 * np.pi, n_puntos)
    r = radio * np.abs(np.cos(n_petalos * angulo / 2))

    x = centro[0] + r * np.cos(angulo)
    y = centro[1] + r * np.sin(angulo)
    puntos = np.column_stack((x, y))

    puntos += rng.normal(0, ruido, puntos.shape)
    return puntos


def clusters(n_clusters, puntos_por_cluster, extension=5.0, desviacion=0.3, semilla=None):
    """n nubes de puntos gaussianas, cada una alrededor de un centro aleatorio.

    - extension: los centros se eligen dentro del cuadrado [-extension, extension]².
    - desviacion: lo "dispersa" que es cada nube.

    Devuelve un array de forma (n_clusters * puntos_por_cluster, 2).
    """
    rng = np.random.default_rng(semilla)

    # Un centro (x, y) aleatorio para cada cluster
    centros = rng.uniform(-extension, extension, size=(n_clusters, 2))

    # Cada cluster: su centro + ruido gaussiano alrededor
    grupos = [
        centro + rng.normal(0, desviacion, size=(puntos_por_cluster, 2))
        for centro in centros
    ]
    # Unimos todos los grupos en un único array
    return np.vstack(grupos)

# circulo = ac.AlfaComplejo(circulo_relleno(50, radio=2, ruido=0.05, semilla=1))
# circulo.plot_alfa(10.0)
# circulo.plot_diagrama_persistencia()
# circulo.plot_codigo_de_barras()

# petalos = ac.AlfaComplejo(flor(1, 100, radio=1, ruido=0.05, semilla=67))
# petalos.plot_alfa(10.0)
# petalos.plot_diagrama_persistencia()
# petalos.plot_codigo_de_barras()

componentes = ac.AlfaComplejo(clusters(3, 100, extension=1.0, desviacion=0.05, semilla=69))
componentes.plot_alfa(10.0)
componentes.plot_diagrama_persistencia()
componentes.plot_codigo_de_barras()