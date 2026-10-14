class ComplejoSimplicial:
    def __init__(self, listaTuplas):
        self.simplices = listaTuplas

    def dimension(self):
        dimension = 0
        for simplice in self.simplices:
            dimension = max(len(simplice) - 1, dimension)
        return dimension

    """
    ? Capaz hay una manera de juntar las caras de dimensión 0 y las
    ? de dimensión mayor a 0 en un solo for, pero no se me ocurre cómo.
    """
    
    # Pura combinatoria. (Variaciones?)
    
    def caras(self):
        caras = set()
        for simplice in self.simplices:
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

    # def caras(self):
    #     caras = set()
    #     for i in range(0, self.dimension()):
    #         # Incluimos los elementos de la lista en el set
    #         caras.update(self.n_caras(i)) 
    #     return sorted(caras)
    """
    ? Si hay alguna manera de calcular solo las caras de cierta dimensión
    ? en vez de calcular todas y luego filtrar escucho sugerencias.
    """
    def n_caras(self, dimension):
        n_caras = set()
        for simplice in self.simplices:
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
    
    # TODO: ver diapos de la clase 1 y el ejemplo del notebook de complejos simpliciales
    
    """
    TODO: Implementar función estrella.
    La estrella de tau es el conjunto de todas las cocaras de tau,
    es decir, todas las caras que contienen a tau.
    """
    def estrella(self, tau):
        caras = self.caras()
        estrella = set()
        for cara in caras:
            if tau in cara:
                estrella.add(cara)
        return estrella

    def c_estrella(self, tau, caras):
        estrella = set()
        for cara in caras:
            if tau in cara:
                estrella.add(cara)
        return estrella
    
    """
    TODO: Implementar función link.
    El link de tau es el conjunto de todos los símplices de tau 
    cuya intersección con la estrella cerrada de tau es vacía.
    (es como el borde de la estrella cerrada de tau??)
    
    La estrella cerrada de tau es el subcomplejo más pequeño que
    contiene a la estrella de tau.
    """
    def link(self, tau): 
        caras = self.caras()
        estrella = self.c_estrella(tau, caras)
        link = set()
        for cara in caras:
            if cara not in estrella:
                link.add(cara)
        return link
    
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