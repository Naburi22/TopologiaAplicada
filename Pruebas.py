import numpy as np

import AlfaComplejo as ac


def nube_circulo(n=300, radio=1.0, sigma=0.03, semilla=0):
    rng = np.random.default_rng(semilla)
    theta = rng.uniform(0, 2 * np.pi, n)
    distancias = radio * np.sqrt(rng.uniform(0, 1, n))

    puntos = np.column_stack((
        distancias * np.cos(theta),
        distancias * np.sin(theta)
    ))
    return puntos + rng.normal(0, sigma, puntos.shape)


def nube_circunferencia(n=300, radio=1.0, sigma=0.03, semilla=1):
    rng = np.random.default_rng(semilla)
    theta = rng.uniform(0, 2 * np.pi, n)

    puntos = np.column_stack((
        radio * np.cos(theta),
        radio * np.sin(theta)
    ))
    return puntos + rng.normal(0, sigma, puntos.shape)


def nube_infinito(n=300, escala=1.0, sigma=0.03, semilla=2):
    rng = np.random.default_rng(semilla)
    theta = rng.uniform(0, 2 * np.pi, n)

    puntos = np.column_stack((
        escala * np.cos(theta),
        escala * np.sin(theta) * np.cos(theta)
    ))
    return puntos + rng.normal(0, sigma, puntos.shape)


def nube_dos_circulos_una_circunferencia(
        n=200, radio=0.55, separacion=1.2,
        sigma=0.03, semilla=3):
    rng = np.random.default_rng(semilla)
    puntos = []

    # Dos círculos rellenos.
    for centro_x in (-separacion, separacion):
        theta = rng.uniform(0, 2 * np.pi, n)
        distancias = radio * np.sqrt(rng.uniform(0, 1, n))

        circulo = np.column_stack((
            centro_x + distancias * np.cos(theta),
            distancias * np.sin(theta)
        ))
        puntos.append(circulo)

    # Una circunferencia adicional.
    theta = rng.uniform(0, 2 * np.pi, n)
    circunferencia = np.column_stack((
        separacion * 2 + radio * np.cos(theta),
        radio * np.sin(theta)
    ))
    puntos.append(circunferencia)

    puntos = np.vstack(puntos)
    return puntos + rng.normal(0, sigma, puntos.shape)

# circulo = ac.AlfaComplejo(nube_circulo())
# circunferencia = ac.AlfaComplejo(nube_circunferencia())
# infinito = ac.AlfaComplejo(nube_infinito())
# dos_circulos_una_circunferencia = ac.AlfaComplejo(nube_dos_circulos_una_circunferencia())

# circulo.plot_diagrama_persistencia()
# circulo.plot_alfa(2.0)
# circulo.plot_codigo_de_barras()
# circunferencia.plot_diagrama_persistencia()
# circunferencia.plot_codigo_de_barras()
# infinito.plot_diagrama_persistencia()
# infinito.plot_codigo_de_barras()
# dos_circulos_una_circunferencia.plot_diagrama_persistencia()
# dos_circulos_una_circunferencia.plot_codigo_de_barras()

cuadrado = ac.AlfaComplejo(np.array([[0, 0], [1, 0], [1, 1], [0, 1]]))
cuadrado.plot_alfa(1.0)
cuadrado.plot_diagrama_persistencia()