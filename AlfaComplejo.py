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
            indice_0, indice_1, indice_2 = sorted(int(indice) for indice in triangulo)

            radio_circ_puntos = self.radio_circunferencia(self.puntos[indice_0], self.puntos[indice_1], self.puntos[indice_2])
            self.complejo.insert([(indice_0, indice_1, indice_2)], radio_circ_puntos)
            
            #TODO: Insertar aristas en el complejo.
            longitud_arista_01 = self.distancia_euclidea(self.puntos[indice_0], self.puntos[indice_1])
            # Calcular el punto medio de la arista, si hay algún punto de la lista de puntos que se encuentre a menor distancia que la mitad de la longitud de la arista, la arista se inserta con el circunradio de los tres puntos, si no, se inserta con la mitad de la longitud de la arista como radio.
            
            longitud_arista_02 = self.distancia_euclidea(self.puntos[indice_0], self.puntos[indice_2])
            
            
            longitud_arista_12 = self.distancia_euclidea(self.puntos[indice_1], self.puntos[indice_2])
            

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

        todos_los_pares = list(dim0) + list(dim1)
        finitos = [
            val for b, d in todos_los_pares
            for val in (b, d)
            if math.isfinite(val)
        ]
        hay_infinito = any(math.isinf(d) for _, d in todos_los_pares)

        dato_min = min(finitos)
        dato_max = max(finitos)
        margen = max((dato_max - dato_min) * 0.05, abs(dato_max) * 0.05, 1e-9)

        min_val = max(0.0, dato_min - margen)
        max_val = dato_max + margen
        pos_infinito = dato_max + margen * 0.5
        
        pares_por_punto = {}
        for dimension, pares in (("H0", dim0), ("H1", dim1)):
            for nacimiento, muerte in pares:
                y = pos_infinito if math.isinf(muerte) else muerte
                clave = (float(nacimiento), float(y))
                texto_muerte = "∞" if math.isinf(muerte) else f"{muerte:.4g}"
                pares_por_punto.setdefault(clave, []).append(
                    f"{dimension}: ({nacimiento:.4g}, {texto_muerte})"
                )

        fig, ax = plt.subplots(figsize=(6, 6))

        # Diagonal de referencia y = x
        ax.plot(
            [min_val, max_val],
            [min_val, max_val],
            "k--",
            alpha=0.6,
        )

        # Línea superior para representar el infinito
        if hay_infinito:
            ax.axhline(
                y=pos_infinito,
                color="gray",
                linestyle=":",
                alpha=0.8,
                label="Infinito (∞)",
            )

        colecciones = []
        
        # Graficar Dimensión 0 (H0)
        if dim0:
            b0 = [b for b, d in dim0]
            d0 = [d if d != float("inf") else pos_infinito for b, d in dim0]
            scatter_h0 = ax.scatter(
                b0,
                d0,
                color="#1f77b4",
                label="Dimensión 0 ($H_0$)",
                s=65,
                alpha=0.85,
                zorder=3,
            )
            colecciones.append(scatter_h0)

        # Graficar Dimensión 1 (H1)
        if dim1:
            b1 = [b for b, d in dim1]
            d1 = [d if d != float("inf") else pos_infinito for b, d in dim1]
            scatter_h1 = ax.scatter(
                b1,
                d1,
                color="#ff7f0e",
                label="Dimensión 1 ($H_1$)",
                s=65,
                alpha=0.85,
                zorder=3,
            )
            colecciones.append(scatter_h1)

        ax.set_xlim(min_val, max_val)
        ax.set_ylim(min_val, max_val)
        ax.set_xlabel("Nacimiento (Birth)")
        ax.set_ylabel("Muerte (Death)")
        ax.set_title(titulo)
        ax.legend(loc="lower right")
        ax.grid(True, linestyle="--", alpha=0.4)
        
        tooltip = ax.annotate(
            "",
            xy=(0, 0),
            xytext=(12, 12),
            textcoords="offset points",
            bbox=dict(boxstyle="round", fc="white", alpha=0.9),
            arrowprops=dict(arrowstyle="->"),
        )
        tooltip.set_visible(False)

        def mostrar_pares(event):
            if event.inaxes == ax:
                for scatter in colecciones:
                    dentro, indices = scatter.contains(event)
                    if dentro:
                        indice = indices["ind"][0]
                        x, y = scatter.get_offsets()[indice]
                        clave = (float(x), float(y))
                        tooltip.xy = clave
                        tooltip.set_text("\n".join(pares_por_punto[clave]))
                        tooltip.set_visible(True)
                        fig.canvas.draw_idle()
                        return

            if tooltip.get_visible():
                tooltip.set_visible(False)
                fig.canvas.draw_idle()

        fig.canvas.mpl_connect("motion_notify_event", mostrar_pares)
        
        plt.tight_layout()
        plt.show()
    
    # TODO: Hacer el diagrama más legible.
    # def plot_codigo_de_barras(self, titulo="Código de barras"):
    #     dim0, dim1 = self.pares_nacimiento_muerte()

    #     if not dim0 and not dim1:
    #         print("Ambas listas de intervalos están vacías.")
    #         return

    #     intervalos = []
    #     for dimension, pares in (("H0", dim0), ("H1", dim1)):
    #         for numero, (nacimiento, muerte) in enumerate(pares, start=1):
    #             intervalos.append((dimension, numero, nacimiento, muerte))

    #     finitos = [
    #         valor
    #         for _, _, nacimiento, muerte in intervalos
    #         for valor in (nacimiento, muerte)
    #         if math.isfinite(valor)
    #     ]

    #     dato_min = min(finitos)
    #     dato_max = max(finitos)
    #     margen = max((dato_max - dato_min) * 0.05, abs(dato_max) * 0.05, 1e-9)

    #     min_val = max(0.0, dato_min - margen)
    #     max_val = dato_max + margen
    #     pos_infinito = dato_max + margen * 0.7

    #     colores = {"H0": "#1f77b4", "H1": "#ff7f0e"}
    #     fig, ax = plt.subplots(figsize=(8, max(4, len(intervalos) * 0.35 + 1)))
    #     barras = []

    #     for posicion, (dimension, numero, nacimiento, muerte) in enumerate(intervalos):
    #         es_infinito = math.isinf(muerte)
    #         extremo = pos_infinito if es_infinito else muerte
    #         color = colores[dimension]

    #         linea, = ax.plot(
    #             [nacimiento, extremo],
    #             [posicion, posicion],
    #             color=color,
    #             linewidth=3,
    #             marker="|",
    #             markersize=9,
    #             picker=6,
    #         )
    #         barras.append(
    #             (linea, dimension, numero, nacimiento, muerte, posicion, extremo)
    #         )

    #         if es_infinito:
    #             ax.annotate(
    #                 "",
    #                 xy=(extremo, posicion),
    #                 xytext=(extremo - margen * 0.2, posicion),
    #                 arrowprops={"arrowstyle": "->", "color": color},
    #             )

    #     ax.set_xlim(min_val, max_val)
    #     ax.set_ylim(-0.5, len(intervalos) - 0.5)
    #     ax.set_yticks(range(len(intervalos)))
    #     ax.set_yticklabels(
    #         [f"{dimension} {numero}" for dimension, numero, _, _ in intervalos]
    #     )
    #     ax.set_xlabel("Filtración")
    #     ax.set_ylabel("Intervalo")
    #     ax.set_title(titulo)
    #     ax.grid(axis="x", linestyle="--", alpha=0.4)

    #     for dimension, color in colores.items():
    #         if any(intervalo[0] == dimension for intervalo in intervalos):
    #             ax.plot([], [], color=color, linewidth=3, label=dimension)
    #     ax.legend(loc="best")

    #     tooltip = ax.annotate(
    #         "",
    #         xy=(0, 0),
    #         xytext=(12, 12),
    #         textcoords="offset points",
    #         bbox=dict(boxstyle="round", fc="white", alpha=0.9),
    #         arrowprops=dict(arrowstyle="->"),
    #     )
    #     tooltip.set_visible(False)

    #     def mostrar_intervalo(event):
    #         if event.inaxes == ax:
    #             for linea, dimension, numero, nacimiento, muerte, y, extremo in barras:
    #                 dentro, _ = linea.contains(event)
    #                 if dentro:
    #                     texto_muerte = "∞" if math.isinf(muerte) else f"{muerte:.4g}"
    #                     tooltip.xy = (extremo, y)
    #                     tooltip.set_text(
    #                         f"{dimension} {numero}: "
    #                         f"[{nacimiento:.4g}, {texto_muerte})"
    #                     )
    #                     tooltip.set_visible(True)
    #                     fig.canvas.draw_idle()
    #                     return

    #         if tooltip.get_visible():
    #             tooltip.set_visible(False)
    #             fig.canvas.draw_idle()

    #     fig.canvas.mpl_connect("motion_notify_event", mostrar_intervalo)

    #     plt.tight_layout()
    #     plt.show()