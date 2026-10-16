class ComplejoSimplicial:
    def __init__(self, listaTuplas):
        self.mapaSimplices = {0.0: listaTuplas}

    def dimension(self):
        dimension = 0
        
        for simplice in self.getSimplices():
            dimension = max(len(simplice) - 1, dimension)
        return dimension

    # Combinaciones de vértices contiguos
    def caras(self):
        caras = set()
        
        for simplice in self.getSimplices():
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
        
        for simplice in self.getSimplices():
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
                if set(tau).issubset(set(cara)):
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
            if not vertices_tau.intersection(set(cara)):
                res.add(cara)
        return sorted(res)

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
    
    def getSimplices(self):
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