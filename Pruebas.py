import numpy as np

import AlfaComplejo as ac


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

petalos = ac.AlfaComplejo(flor(2, 100, radio=1, ruido=0.05, semilla=67))
petalos.plot_alfa(10.0)
petalos.plot_diagrama_persistencia()
petalos.plot_codigo_de_barras()

# componentes = ac.AlfaComplejo(clusters(3, 30, extension=5.0, desviacion=0.05, semilla=1))
# componentes.plot_alfa(10.0)
# componentes.plot_diagrama_persistencia()
# componentes.plot_codigo_de_barras()