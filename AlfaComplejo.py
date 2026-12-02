import math

import matplotlib.colors
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Delaunay, Voronoi, voronoi_plot_2d

#TODO: Cambiar el import para el notebook.
import ComplejoSimplicial as cs


class AlfaComplejo:
    def __init__(self, listaPuntos):
        self.puntos = listaPuntos
        self.complejo = cs.ComplejoSimplicial([(i,) for i in range(len(listaPuntos))])
        self.crearComplejo(listaPuntos)
    
    def crearComplejo (self, listaPuntos):
        delaunay = Delaunay(listaPuntos)
        # Mapa para guardar las aristas, los vértices que forman triángulos con ellas y sus circunradios.
        mapa_aristas = {}

        # Introducimos los triángulos en el complejo y llenamos el mapa de aristas.
        for triangulo in delaunay.simplices:
            indice_0, indice_1, indice_2 = sorted(int(indice) for indice in triangulo)

            radio_circ_puntos = self.radio_circunferencia(
                self.puntos[indice_0],
                self.puntos[indice_1],
                self.puntos[indice_2]
            )
            self.complejo.insert([(indice_0, indice_1, indice_2)], radio_circ_puntos)
            
            for u, v, w in [
                (indice_0, indice_1, indice_2),
                (indice_0, indice_2, indice_1),
                (indice_1, indice_2, indice_0)
                ]:
                mapa_aristas.setdefault((u, v), []).append((w, radio_circ_puntos))
        
        # Insertamos las aristas en el complejo.
        for (u, v), candidatos in mapa_aristas.items():
            longitud_arista = self.distancia_euclidea(self.puntos[u], self.puntos[v])
            punto_medio = (self.puntos[u] + self.puntos[v]) / 2
            
            radios_candidatos = []
            for w, radio in candidatos:
                if self.distancia_euclidea(self.puntos[w], punto_medio) < longitud_arista / 2:
                    radios_candidatos.append(radio)

            radio_arista = min(radios_candidatos, default=longitud_arista / 2)
            self.complejo.insert([(u, v)], radio_arista)

    def distancia_euclidea(self, punto1, punto2):
        return math.sqrt((punto1[0] - punto2[0])**2 + (punto1[1] - punto2[1])**2)
    
    # Los tres puntos pueden estar alineados, pero sabiendo que solo entran triángulos como parámetro se sabe que no va a ocurrir.
    def radio_circunferencia(self, punto1, punto2, punto3):
        a = self.distancia_euclidea(punto1, punto2)
        b = self.distancia_euclidea(punto1, punto3)
        c = self.distancia_euclidea(punto2, punto3)
        area = self.area_triangulo(punto1, punto2, punto3)

        return (a * b * c) / (4 * area)
    
    def area_triangulo(self, punto1, punto2, punto3):
        return float(abs((punto2[0] - punto1[0]) * (punto3[1] - punto1[1]) - (punto2[1] - punto1[1]) * (punto3[0] - punto1[0]))) / 2

    def filtracion(self, flotante):
        return self.complejo.filtracion(flotante)
    
    def filtracon_completa(self):
        return self.complejo.get_simplices()
    
    def umbral(self, tau):
        return self.complejo.umbral(tau)

    def lista_umbrales(self):
        return self.complejo.lista_umbrales()
    
    def plot_alfa(self, r):
        voronoi_plot_2d(Voronoi(self.puntos), show_vertices=False, line_width=2, line_colors='blue' )
        c = np.ones(len(self.puntos))

        complejoFiltrado = cs.ComplejoSimplicial(self.complejo.filtracion(r))
        triangulos = complejoFiltrado.n_caras(2)

        cmap = matplotlib.colors.ListedColormap("limegreen")
        if triangulos != [()]:
            plt.tripcolor(self.puntos[:,0], self.puntos[:,1], triangulos, c, edgecolor="k", lw=2, cmap=cmap)

        for arista in complejoFiltrado.n_caras(1):
            if not any(complejoFiltrado.es_cocara(arista, triangulo) for triangulo in triangulos):
                extremos = self.puntos[list(arista)]
                plt.plot(extremos[:, 0], extremos[:, 1], color="k", linewidth=2)
        plt.plot(self.puntos[:,0], self.puntos[:,1], 'ko')
        plt.show()

    def plot_all_alfa(self):
        for value in self.complejo.lista_umbrales():
            self.plot_alfa(value)
            plt.show()
    
    def pares_nacimiento_muerte(self):
        lista_simplices = self.complejo.get_simplices()
        (matriz, lows) = self.complejo.algoritmo_matricial()
        par = ()
        pares_dim0 = []
        pares_dim1 = []
        for j in range(len(lows)):
            if lows[j] != -1:
                par = (lows[j], j)            
            else:
                if self.columna_nula(matriz[j]) and j not in lows: 
                    par = (j, -1)
                else:
                    continue
            
            simplice_nacimiento = lista_simplices[par[0]]
            radio_nacimiento = self.complejo.umbral(simplice_nacimiento)
            if par[1] != -1:
                simplice_muerte = lista_simplices[par[1]]
                radio_muerte = self.complejo.umbral(simplice_muerte)
            else:
                radio_muerte = float('inf')
            
            if len(simplice_nacimiento) == 1:
                pares_dim0.append((radio_nacimiento, radio_muerte))
            else:
                pares_dim1.append((radio_nacimiento, radio_muerte))
        
        return (pares_dim0, pares_dim1)
    
    def columna_nula(self, columna):
        for elem in columna:
            if elem != 0:
                return False
        return True
    
    def plot_diagrama_persistencia(self):
        (dim0, dim1) = self.pares_nacimiento_muerte()

        if not dim0 and not dim1:
            print("Ambas listas de intervalos están vacías.")
            return

        todos_los_pares = dim0 + dim1
        finitos = [
            valor
            for nacimiento, muerte in todos_los_pares
            for valor in (nacimiento, muerte)
            if math.isfinite(valor)
        ]
        hay_infinito = any(math.isinf(muerte) for _, muerte in todos_los_pares)

        dato_min = min(finitos)
        dato_max = max(finitos)
        margen = max((dato_max - dato_min) * 0.05, abs(dato_max) * 0.05, 1e-9)

        min_val = max(0.0, dato_min - margen)
        max_val = dato_max + margen
        pos_infinito = dato_max + margen * 0.5

        fig, ax = plt.subplots(figsize=(6, 6))

        ax.plot([min_val, max_val], [min_val, max_val], "k--", alpha=0.6)

        if hay_infinito:
            ax.axhline(
                y=pos_infinito,
                color="gray",
                linestyle=":",
                alpha=0.8,
                label="∞",
            )

        for pares, color, etiqueta in (
            (dim0, "#1f77b4", "$dgm_0$"),
            (dim1, "#ff7f0e", "$dgm_1$"),
        ):
            if pares:
                nacimientos = [nacimiento for nacimiento, _ in pares]
                muertes = [
                    pos_infinito if math.isinf(muerte) else muerte
                    for _, muerte in pares
                ]
                ax.scatter(
                    nacimientos,
                    muertes,
                    color=color,
                    label=etiqueta,
                    s=65,
                    alpha=0.85,
                    zorder=3,
                )

        ax.set_xlim(min_val, max_val)
        ax.set_ylim(min_val, max_val)
        ax.set_xlabel("Nacimiento (Birth)")
        ax.set_ylabel("Muerte (Death)")
        ax.set_title("Diagrama de persistencia")
        ax.legend(loc="lower right")
        ax.grid(True, linestyle="--", alpha=0.4)

        plt.tight_layout()
        plt.show()
    
    def plot_codigo_de_barras(self):
        dim0, dim1 = self.pares_nacimiento_muerte()

        dim0_visibles = [
            (nacimiento, muerte)
            for nacimiento, muerte in dim0
            if math.isinf(muerte) or muerte > nacimiento
        ]
        dim1_visibles = [
            (nacimiento, muerte)
            for nacimiento, muerte in dim1
            if math.isinf(muerte) or muerte > nacimiento
        ]

        if not dim0_visibles and not dim1_visibles:
            print("No hay barras de longitud positiva para mostrar.")
            return

        todos_los_pares = dim0_visibles + dim1_visibles
        finitos = [
            valor
            for nacimiento, muerte in todos_los_pares
            for valor in (nacimiento, muerte)
            if math.isfinite(valor)
        ]
        hay_infinito = any(math.isinf(muerte) for _, muerte in todos_los_pares)

        dato_min = min(finitos)
        dato_max = max(finitos)
        margen = max((dato_max - dato_min) * 0.05, abs(dato_max) * 0.05, 1e-9)

        min_val = max(0.0, dato_min - margen)
        max_val = dato_max + margen
        pos_infinito = dato_max + margen * 0.5

        fig, ax = plt.subplots(figsize=(8, 5))

        if hay_infinito:
            ax.axvline(
                pos_infinito,
                color="gray",
                linestyle=":",
                alpha=0.8,
                label="∞",
            )

        fila = 0
        posiciones_y = []
        etiquetas_y = []
        hay_seccion = False

        for pares, color, etiqueta, etiqueta_y in (
            (dim0_visibles, "#1f77b4", "$dgm_0$", r"$H_0$"),
            (dim1_visibles, "#ff7f0e", "$dgm_1$", r"$H_1$"),
        ):
            if not pares:
                continue

            primera_fila = fila

            for indice, (nacimiento, muerte) in enumerate(pares):
                es_infinito = math.isinf(muerte)
                fin = pos_infinito if es_infinito else muerte

                ax.hlines(
                    fila,
                    nacimiento,
                    fin,
                    color=color,
                    linewidth=2,
                    label=etiqueta if indice == 0 else None,
                )

                if es_infinito:
                    ax.plot(pos_infinito, fila, marker=">", color=color)

                fila += 1

            posiciones_y.append((primera_fila + fila - 1) / 2)
            etiquetas_y.append(etiqueta_y)

            if hay_seccion:
                ax.axhline(primera_fila - 0.5, color="gray", linewidth=0.8, alpha=0.5)

            hay_seccion = True

        ax.set_xlim(min_val, max_val)
        ax.set_ylim(-0.5, max(fila - 0.5, 0.5))
        ax.set_title("Código de barras")
        ax.set_xlabel("Tiempo")
        ax.set_yticks(posiciones_y)
        ax.set_yticklabels(etiquetas_y)
        ax.legend(loc="lower right")
        ax.grid(axis="x", linestyle="--", alpha=0.4)

        plt.tight_layout()
        plt.show()