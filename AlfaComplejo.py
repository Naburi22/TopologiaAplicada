import math

from scipy.spatial import Delaunay

import ComplejoSimplicial as cs


class AlfaComplejo:
    def __init__(self, listaPuntos):
        self.puntos = listaPuntos
        self.complejo = self.crearComplejo(listaPuntos)
    
    def crearComplejo (self, listaPuntos):
        res = cs.ComplejoSimplicial([(i,) for i in range(len(listaPuntos))])
        delaunay = Delaunay(listaPuntos)
        return res
    
    def distancia_euclidea(self, punto1, punto2):
        return math.sqrt((punto1[0] - punto2[0])**2 + (punto1[1] - punto2[1])**2)
    
    # TODO: Los tres puntos pueden estar alineados, pero sabiendo qué va a entrar como parámetro se sabe que no va a ocurrir. Si quieres añadir robustez, adelante.
    def radio_circunferencia(self, punto1, punto2, punto3):
        a = self.distancia_euclidea(punto1, punto2)
        b = self.distancia_euclidea(punto1, punto3)
        c = self.distancia_euclidea(punto2, punto3)
        area = self.area_triangulo(punto1, punto2, punto3)

        return (a * b * c) / (4 * area)
    
    def area_triangulo(self, punto1, punto2, punto3):
        return abs((punto2[0] - punto1[0]) * (punto3[1] - punto1[1]) - (punto2[1] - punto1[1]) * (punto3[0] - punto1[0])) / 2