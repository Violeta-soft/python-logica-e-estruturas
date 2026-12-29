cuadrados = [x ** 2 for x in range(6)]
pares = [x for x in range(10) if x % 2 == 0]
etiquetas = ["par" if x % 2 == 0 else "impar" for x in range(3)]
print(cuadrados)
print(pares)
print(etiquetas)