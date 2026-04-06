class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class BST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)
        if valor < nodo.valor:
            nodo.izquierda = self._insertar(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._insertar(nodo.derecha, valor)
        return nodo

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None or nodo.valor == valor:
            return nodo
        if valor < nodo.valor:
            return self._buscar(nodo.izquierda, valor)
        return self._buscar(nodo.derecha, valor)

    def inorder(self, nodo="__raiz__"):
        if nodo == "__raiz__":
            nodo = self.raiz
        if nodo:
            yield from self.inorder(nodo.izquierda)
            yield nodo.valor
            yield from self.inorder(nodo.derecha)

    def minimo(self):
        if self.raiz is None:
            return None
        nodo_actual = self.raiz
        while nodo_actual.izquierda is not None:
            nodo_actual = nodo_actual.izquierda
        return nodo_actual.valor

    def maximo(self):
        if self.raiz is None:
            return None
        nodo_actual = self.raiz
        while nodo_actual.derecha is not None:
            nodo_actual = nodo_actual.derecha
        return nodo_actual.valor

    def top_n(self, n):
        todos = list(self.inorder())
        todos_desc = todos[::-1]
        return todos_desc[:n]


print("=== TORNEO DEPORTIVO ===")
print()

torneo = BST()
puntos = [3200, 4100, 1800, 5000, 2700, 3900, 4600]
for p in puntos:
    torneo.insertar(p)

print("Puntuaciones insertadas:", puntos)
print("Puntuaciones ordenadas:", list(torneo.inorder()))
print()
print("Minimo:", torneo.minimo())
print("Maximo:", torneo.maximo())
print("Top 3: ", torneo.top_n(3))
print("Top 5: ", torneo.top_n(5))
