import math

import matplotlib.colors
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Delaunay, Voronoi, voronoi_plot_2d

import ComplejoSimplicial


class AlfaComplejo:
    def __init__(self, listaPuntos):
        self.puntos = listaPuntos
        self.complejo = ComplejoSimplicial([(i,) for i in range(len(listaPuntos))])
        self.crearComplejo(listaPuntos)
    
    def crearComplejo (self, listaPuntos):
        delaunay = Delaunay(listaPuntos)

        for triangulo in delaunay.simplices:
            indice_1 = int(triangulo[0])
            indice_2 = int(triangulo[1])
            indice_3 = int(triangulo[2])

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
        return self.complejo.getSimplices()
    
    def umbral(self, tau):
        return self.complejo.umbral(tau)

    def lista_umbrales(self):
        return self.complejo.lista_umbrales()
    
    def plot_alfa(self, r):
        voronoi_plot_2d(Voronoi(self.puntos), show_vertices=False, line_width=2, line_colors='blue' )
        c = np.ones(len(self.puntos))

        complejoFiltrado = ComplejoSimplicial(self.complejo.filtracion(r))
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
        pass