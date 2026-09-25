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
    
    """
    ? Si hay alguna manera de calcular solo las caras de cierta dimensión
    ? en vez de calcular todas y luego filtrar escucho sugerencias.
    """
    def n_caras(self, dimension):
        caras = self.caras()
        n_caras = set()
        for cara in caras:
            if len(cara) - 1 == dimension:
                n_caras.add(cara)
        return sorted(n_caras)

    # TODO: ver diapos de la clase 1 y el ejemplo del notebook de complejos simpliciales
    
    """
    TODO: Implementar función estrella.
    La estrella de tau es el conjunto de todas las cocaras de tau,
    es decir, todas las caras que contienen a tau.
    """
    def estrella(self): pass
    
    """
    TODO: Implementar función link.
    El link de tau es el conjunto de todos los símplices de tau 
    cuya intersección con la estrella cerrada de tau es vacía.
    (es como el borde de la estrella cerrada de tau??)
    
    La estrella cerrada de tau es el subcomplejo más pequeño que
    contiene a la estrella de tau.
    """
    def link(self): pass