class Nodo:
    def __init__(self, valor):
        self.valor = valor          
        self.hijos = []             

    def agregar_hijo(self, nodo_hijo):
        """Agrega un nodo hijo al nodo actual"""
        self.hijos.append(nodo_hijo)

    def __repr__(self):
        return str(self.valor)

class Arbol:
    def __init__(self, raiz):
        self.raiz = Nodo(raiz)      

    def buscar(self, valor, nodo_actual=None):
        """Busca un nodo por su valor"""
        if nodo_actual is None:
            nodo_actual = self.raiz

        if nodo_actual.valor == valor:
            return nodo_actual

        for hijo in nodo_actual.hijos:
            encontrado = self.buscar(valor, hijo)
            if encontrado:
                return encontrado
        return None

    def insertar_hijo(self, padre, valor_hijo):
        """Inserta un nuevo nodo hijo en el nodo padre indicado"""
        nodo_padre = self.buscar(padre)
        if nodo_padre:
            nuevo_hijo = Nodo(valor_hijo)
            nodo_padre.agregar_hijo(nuevo_hijo)
            print(f"Nodo '{valor_hijo}' agregado como hijo de '{padre}'.")
        else:
            print(f"Nodo padre '{padre}' no encontrado.")

    def mostrar(self, nodo=None, nivel=0):
        """Muestra el árbol en forma jerárquica"""
        if nodo is None:
            nodo = self.raiz

        print("   " * nivel + f"- {nodo.valor}")
        for hijo in nodo.hijos:
            self.mostrar(hijo, nivel + 1)

    def obtener_hojas(self, nodo=None, hojas=None):
        """Devuelve una lista con todos los nodos hoja"""
        if hojas is None:
            hojas = []
        if nodo is None:
            nodo = self.raiz

        if not nodo.hijos:
            hojas.append(nodo.valor)
        else:
            for hijo in nodo.hijos:
                self.obtener_hojas(hijo, hojas)
        return hojas

    def altura(self, nodo=None):
        """Devuelve la altura del árbol"""
        if nodo is None:
            nodo = self.raiz
        if not nodo.hijos:
            return 0
        return 1 + max(self.altura(hijo) for hijo in nodo.hijos)

    def grado(self, nodo=None):
        """Devuelve el grado máximo (número de hijos) del árbol"""
        if nodo is None:
            nodo = self.raiz
        max_grado = len(nodo.hijos)
        for hijo in nodo.hijos:
            max_grado = max(max_grado, self.grado(hijo))
        return max_grado

if __name__ == "__main__":
    print("=== CREACIÓN DEL ÁRBOL ===\n")

    arbol = Arbol("A")

    arbol.insertar_hijo("A", "B")
    arbol.insertar_hijo("A", "C")

    arbol.insertar_hijo("B", "D")
    arbol.insertar_hijo("B", "E")
    arbol.insertar_hijo("B", "F")

    arbol.insertar_hijo("C", "G")
    arbol.insertar_hijo("C", "H")

    arbol.insertar_hijo("D", "I")
    arbol.insertar_hijo("F", "J")
    arbol.insertar_hijo("F", "K")
    arbol.insertar_hijo("H", "L")

    print("\n=== ESTRUCTURA DEL ÁRBOL ===")
    arbol.mostrar()

    print("\n=== NODOS HOJA ===")
    print(arbol.obtener_hojas())

    print("\n=== ALTURA DEL ÁRBOL ===")
    print(arbol.altura())

    print("\n=== GRADO DEL ÁRBOL ===")
    print(arbol.grado())