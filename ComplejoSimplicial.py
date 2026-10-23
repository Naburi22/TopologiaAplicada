class ComplejoSimplicial:
    def __init__(self, listaTuplas):
        self.mapaSimplices = {0.0: listaTuplas}
    
    def __str__(self):
        return str(self.get_simplices())

    def dimension(self):
        dimension = 0
        
        for simplice in self.get_simplices():
            dimension = max(len(simplice) - 1, dimension)
        return dimension

    # Combinaciones de vértices contiguos
    def caras(self):
        caras = set()
        
        for simplice in self.get_simplices():
            # Incluimos los vértices
            for i in range(len(simplice)):
                caras.add((simplice[i],))
            # Incluimos caras de dimensión mayor que 0
            for i in range(len(simplice)):
                for j in range(i+1, len(simplice)):
                    for k in range(len(simplice), j - 1, -1):
                        nueva_cara = (simplice[i],) + simplice[j:k]
                        caras.add(nueva_cara)
        return sorted(caras)
        
    def n_caras(self, dimension):
        n_caras = set()
        
        for simplice in self.get_simplices():
            if len(simplice) >= dimension + 1:
                self.n_caras_aux((), tuple(simplice), dimension, n_caras)
        return sorted(n_caras)
    
    def n_caras_aux(self, head, rest, dimension, caras):
        if len(head) == dimension + 1:
            caras.add(head)
        elif not rest:
            return
        else:
            self.n_caras_aux(head + (rest[0],), rest[1:], dimension, caras)
            self.n_caras_aux(head, rest[1:], dimension, caras)

        return sorted(caras)

    def estrella(self, tau):
        res = set()
        res.add(tau)
        dimension_tau = len(tau) - 1
        
        for i in range(dimension_tau + 1, self.dimension() + 1):
            for cara in self.n_caras(i):
                if self.es_cocara(tau, cara):
                    res.add(cara)
        return sorted(res)

    def estrella_cerrada(self, tau):
        res = set()
        res.add(tau)
        estrella_tau = ComplejoSimplicial(list(self.estrella(tau)))
        return estrella_tau.caras()
        
    def link(self, tau): 
        estrella_cerrada_tau = self.estrella_cerrada(tau)
        vertices_tau = set(tau)
        res = set()
        
        for cara in estrella_cerrada_tau:
            # si la intersección de tau con cara es vacía, cara pertenece al link de tau
            if not vertices_tau.intersection(set(cara)):
                res.add(cara)
        return sorted(res)
    
    def es_cocara(self, sigma, tau):
        # Sin la primera condición podríamos considerar un conjunto vacío como cocara.
        return len(set(sigma)) > 0 and set(sigma).issubset(set(tau))

    def euler(self):
        euler = 0
        
        for i in range(self.dimension()):
            euler += (-1)**i * len(self.n_caras(i))
        return euler
        
    def componentes_conexas(self):
        vertices = list()
        for vertice in self.n_caras(0):
            vertices.append(vertice[0])
        visitados = set()
        caras = self.caras()
        componentes = 0
        
        for i in range(len(vertices)):
            if vertices[i] not in visitados:
                visitados.add(vertices[i])
                componentes += 1
                for cara in caras:
                    if vertices[i] in cara:
                        for vertice in cara:
                            visitados.add(vertice)
                            
        return componentes
    
    """
    Al introducir un simplice que ya existe en el complejo se actualiza
    su flotante si es menor que el original. (Decisión de diseño)
    """
    def insert(self, lista, flotante):
        if flotante not in self.mapaSimplices:
            self.mapaSimplices[flotante] = list()
        listaFlotante = self.mapaSimplices[flotante]
        for simplice in lista:
            key = self.contains(simplice)
            if key is not None:
                if key > flotante:
                    self.mapaSimplices[key].remove(simplice)
                    listaFlotante.append(simplice)
            else:
                listaFlotante.append(simplice)
        listaFlotante.sort(key = len)
        self.mapaSimplices = dict(sorted(self.mapaSimplices.items()))

    def contains(self, simplice):
        for key in self.mapaSimplices:
            if simplice in self.mapaSimplices[key]:
                return key
        return None
    
    def get_simplices(self):
        res = list()
        
        for lista in self.mapaSimplices.values():
            res += lista
        return res

    def filtracion(self, flotante):
        res = list()
        
        for key in self.mapaSimplices:
            if key <= flotante:
                res += self.mapaSimplices[key]
        return res
    
    def umbral(self, tau):
        for key in self.mapaSimplices:
            if tau in self.mapaSimplices[key]:
                return key
        return None
    
    def matriz_borde(self, p):
        n_caras_p = self.n_caras(p)
        n_caras_p_menos_1 = self.n_caras(p - 1)
        output = []
        
        # Si no hay caras de dimensión p o p-1, la matriz es vacía.
        if len(n_caras_p) == 0 or len(n_caras_p_menos_1) == 0:
            return output
        
        for i in range(len(n_caras_p_menos_1)):
            fila = []
            for j in range(len(n_caras_p)):
                if self.es_cocara(n_caras_p_menos_1[i], n_caras_p[j]):
                    fila.append(1)
                else:
                    fila.append(0)
            output.append(fila)
        return output
    
    def print_matriz(self, matriz):
        for fila in matriz:
            print(list(fila))
            
    def permutar_fila(self, matriz, ind_1, ind_2):
        fila = matriz[ind_1]
        matriz[ind_1] = matriz[ind_2]
        matriz[ind_2] = fila
        return matriz

    def permutar_columna(self, matriz, ind_1, ind_2):
        for ind_fila in range(len(matriz)):
            elem_columna = matriz[ind_fila][ind_1]
            matriz[ind_fila][ind_1] = matriz[ind_fila][ind_2]
            matriz[ind_fila][ind_2] = elem_columna
        return matriz

    def suma_z2(self, elem_1, elem_2):
        if(elem_1 != elem_2):
            return 1
        return 0

    # suma la fila_2 a la fila_1 y lo almacena en fila_1
    def sumar_filas_matriz(self, matriz, ind_fila_1, ind_fila_2, ind_diagonal):
        for ind_columna in range(ind_diagonal, len(matriz[0])):
            matriz[ind_fila_1][ind_columna] = self.suma_z2(matriz[ind_fila_1][ind_columna], matriz[ind_fila_2][ind_columna])
        return matriz

    """
    Al sumar primero por filas sabemos que la columna es todo 0, excepto el 1 que queremos mantener, por lo
    que podemos recorrer la fila desde el índice de la diagonal y poner a 0 todos los 1 que encontremos.
    """
    def sumar_columna_matriz(self, matriz, ind_diagonal, ind_columna_inicial):
        for ind_columna in range(ind_columna_inicial, len(matriz[0])):
            if(matriz[ind_diagonal][ind_columna] == 1):
                matriz[ind_diagonal][ind_columna] = 0
        return matriz

    def limpiar_fila_y_columna(self, matriz, ind_diagonal):
        for ind_fila in range(ind_diagonal + 1, len(matriz)):
            if(matriz[ind_fila][ind_diagonal] == 1):
                self.sumar_filas_matriz(matriz, ind_fila, ind_diagonal, ind_diagonal)
        for ind_columna in range(ind_diagonal + 1, len(matriz[0])):
            if(matriz[ind_diagonal][ind_columna] == 1):
                matriz = self.sumar_columna_matriz(matriz, ind_diagonal, ind_columna)

    def forma_normal_Smith(self, matriz):
        # Si la matriz es vacía, devolvemos la matriz y 0, 0.
        """
        ! PREGUNTAR AL PROFE
        ? ¿Tiene sentido calcular Zp y Bp si no hay caras de dimensión p o p-1?
        ? Tiene sentido que la matriz sea vacía, pero no sé si tiene sentido calcular Zp y Bp.
        ? ¿Qué deberíamos devolver en ese caso?
        """
        if(len(matriz) == 0 or len(matriz[0]) == 0):
            return [matriz, 0, 0]
        
        b = 0
        z = len(matriz[0])
        pos = self.hay_unos(matriz, 0, 0)
        
        while(pos != (-1, -1)):
            if(matriz[b][b] == 0):
                # Cambiar el 0 de la diagonal por el 1 devuelto por hay_unos, permutando filas y columnas.
                matriz = self.permutar_fila(matriz, b, pos[0])
                matriz = self.permutar_columna(matriz, b, pos[1])
            self.limpiar_fila_y_columna(matriz, b)
            b += 1
            z -= 1
            pos = self.hay_unos(matriz, b, b)
        return [matriz, b, z]

    def hay_unos(self, matriz, f_inicial, col_inicial):
        for fila in range(f_inicial, len(matriz)):
            for col in range(col_inicial, len(matriz[0])):
                if(matriz[fila][col] == 1): 
                    return (fila, col)
        return (-1, -1)
    
    def betti(self, p):
        z = self.forma_normal_Smith(self.matriz_borde(p))[2]
        b = self.forma_normal_Smith(self.matriz_borde(p + 1))[1]
        return z - b