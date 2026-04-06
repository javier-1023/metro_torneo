from collections import deque

metro = {
    "Portal Norte":   ["Toberín"],
    "Toberín":        ["Portal Norte", "Calle 142"],
    "Calle 142":      ["Toberín", "Calle 127"],
    "Calle 127":      ["Calle 142", "Pepe Sierra", "Alcalá"],
    "Pepe Sierra":    ["Calle 127", "Niza"],
    "Alcalá":         ["Calle 127", "Calle 100"],
    "Niza":           ["Pepe Sierra", "Calle 100"],
    "Calle 100":      ["Alcalá", "Niza", "Virrey"],
    "Virrey":         ["Calle 100", "Centro"],
    "Centro":         ["Virrey", "Portal Sur"],
    "Portal Sur":     ["Centro"],
}

def ruta_minima(grafo, origen, destino):
    if origen not in grafo or destino not in grafo:
        return None

    if origen == destino:
        return [origen]

    visitados = set()
    visitados.add(origen)

    cola = deque()
    cola.append([origen])

    while cola:
        camino_actual = cola.popleft()
        nodo_actual = camino_actual[-1]

        for vecino in grafo[nodo_actual]:
            if vecino == destino:
                return camino_actual + [vecino]

            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(camino_actual + [vecino])

    return None


print("=== SISTEMA DE METRO ===")
print()

ruta = ruta_minima(metro, "Portal Norte", "Centro")
print("Ruta Portal Norte a Centro:")
print(" -> ".join(ruta))
print(f"Total de paradas: {len(ruta) - 1}")
print()

ruta2 = ruta_minima(metro, "Portal Norte", "Portal Sur")
print("Ruta Portal Norte a Portal Sur:")
print(" -> ".join(ruta2))
print(f"Total de paradas: {len(ruta2) - 1}")
print()

ruta3 = ruta_minima(metro, "Niza", "Toberín")
print("Ruta Niza a Toberín:")
print(" -> ".join(ruta3))
print(f"Total de paradas: {len(ruta3) - 1}")
