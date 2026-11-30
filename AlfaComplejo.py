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

        for triangulo in delaunay.simplices:
            indice_1, indice_2, indice_3 = sorted(int(indice) for indice in triangulo)

            radio_puntos_1_2 = self.distancia_euclidea(self.puntos[triangulo[0]], self.puntos[triangulo[1]])/2
            radio_puntos_1_3 = self.distancia_euclidea(self.puntos[triangulo[0]], self.puntos[triangulo[2]])/2
            radio_puntos_2_3 = self.distancia_euclidea(self.puntos[triangulo[1]], self.puntos[triangulo[2]])/2
            radio_circ_puntos = self.radio_circunferencia(self.puntos[triangulo[0]], self.puntos[triangulo[1]], self.puntos[triangulo[2]])

            if(radio_puntos_1_2 < radio_circ_puntos):
                self.complejo.insert([(indice_1, indice_2)], radio_puntos_1_2)
            else:
                self.complejo.insert([(indice_1, indice_2)], radio_circ_puntos)
            if(radio_puntos_1_3 < radio_circ_puntos):
                self.complejo.insert([(indice_1, indice_3)], radio_puntos_1_3)
            else:
                self.complejo.insert([(indice_1, indice_3)], radio_circ_puntos)
            if(radio_puntos_2_3 < radio_circ_puntos):
                self.complejo.insert([(indice_2, indice_3)], radio_puntos_2_3)
            else:
                self.complejo.insert([(indice_2, indice_3)], radio_circ_puntos)
            self.complejo.insert([(indice_1, indice_2, indice_3)], radio_circ_puntos)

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
        tupla = self.complejo.algoritmo_matricial()
        matriz = tupla[0]
        lows = tupla[1]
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
    
    def plot_diagrama_persistencia(self, titulo="Diagrama de Persistencia"):
        listas = self.pares_nacimiento_muerte()
        dim0 = listas[0]
        dim1 = listas[1]

        if not dim0 and not dim1:
            print("Ambas listas de intervalos están vacías.")
            return

        # Recopilar todos los valores finitos para calcular la escala del gráfico
        todos_los_pares = list(dim0) + list(dim1)
        finitos = [val for b, d in todos_los_pares for val in (b, d) if val != float("inf")]

        max_val = 10.0
        min_val = 0.0
        pos_infinito = max_val * 0.95

        fig, ax = plt.subplots(figsize=(6, 6))

        # Diagonal de referencia y = x
        ax.plot(
            [min_val, max_val],
            [min_val, max_val],
            "k--",
            alpha=0.6,
            label="Diagonal (y = x)",
        )

        # Línea superior para representar el infinito
        ax.axhline(
            y=pos_infinito,
            color="gray",
            linestyle=":",
            alpha=0.8,
            label="Infinito (∞)",
        )

        # Graficar Dimensión 0 (H0)
        if dim0:
            b0 = [b for b, d in dim0]
            d0 = [d if d != float("inf") else pos_infinito for b, d in dim0]
            ax.scatter(
                b0,
                d0,
                color="#1f77b4",
                label="Dimensión 0 ($H_0$)",
                s=65,
                alpha=0.85,
                zorder=3,
            )

        # Graficar Dimensión 1 (H1)
        if dim1:
            b1 = [b for b, d in dim1]
            d1 = [d if d != float("inf") else pos_infinito for b, d in dim1]
            ax.scatter(
                b1,
                d1,
                color="#ff7f0e",
                label="Dimensión 1 ($H_1$)",
                s=65,
                alpha=0.85,
                zorder=3,
            )

        ax.set_xlim(min_val, max_val)
        ax.set_ylim(min_val, max_val)
        ax.set_xlabel("Nacimiento (Birth)")
        ax.set_ylabel("Muerte (Death)")
        ax.set_title(titulo)
        ax.legend(loc="lower right")
        ax.grid(True, linestyle="--", alpha=0.4)
        plt.tight_layout()
        plt.show()
    
    def plot_codigo_de_barras(self):
        pass