import math

import ComplejoSimplicial as cs


class VRComplejo:
    def __init__(self, listaPuntos):
        self.puntos = listaPuntos
        self.distancias = self.calcular_distancias(listaPuntos)
        vertices = [(i,) for i in range(len(listaPuntos))]
        self.complejo = cs.ComplejoSimplicial(vertices)
        self.crearComplejo(listaPuntos, self.distancias)
    
    def calcular_distancias(self, listaPuntos):
        matriz_distancias = []
        for i in range(len(listaPuntos)):
            fila = []
            for j in range(len(listaPuntos)):
                distancia = self.distancia_euclidea(listaPuntos[i], listaPuntos[j])
                fila.append(distancia)
            matriz_distancias.append(fila)
        return matriz_distancias
    
    def distancia_euclidea(self, punto1, punto2):
            return math.sqrt((punto1[0] - punto2[0])**2 + (punto1[1] - punto2[1])**2)
    
    def crearComplejo(self, listaPuntos, distancias):
        n = len(listaPuntos)

        for i in range(n):
            self.ampliar(n, distancias, (i,), i + 1, 0.0)
    
    def ampliar(self, n, distancias, cara, siguiente_indice, radio):
        for v in range(siguiente_indice, n):
            nuevo_radio = radio
            # El diámetro solo puede aumentar por las distancias al vértice nuevo.
            for u in cara:
                nuevo_radio = max(nuevo_radio, distancias[u][v] / 2)
            nueva_cara = cara + (v,)
            self.complejo.insert([nueva_cara], nuevo_radio)
            # Continuar ampliando la cara para generar dimensiones superiores.
            self.ampliar(n, distancias, nueva_cara, v + 1, nuevo_radio)
    
    def filtracion(self, flotante):
        return self.complejo.filtracion(flotante)
    
    def filtracion_completa(self):
        return self.complejo.filtracion_completa()
    
    def umbral(self, tau):
        return self.complejo.umbral(tau)

    def lista_umbrales(self):
        return self.complejo.lista_umbrales()