frutas=[]
frutas.append('uva')
frutas.insert(0,'mango')
frutas.extend(['manzana', 'pera','guayaba', 'naranja'])
print('Las frutas son: {} '.format(frutas))

frutas.pop()
print('Las frutas son: {} '.format(frutas))

frutas[2] = 'caimito'
print('Las frutas son: {} '.format(frutas))

frutas.remove('pera')
print('Las frutas son: {} '.format(frutas))

'''frutas.sort()      #remueve la lista
print('Las frutas son: {} '.format(frutas))
'''
del frutas[2]
print('Las frutas son: {} '.format(frutas))

frutas.clear()
print('Las frutas son: {} '.format(frutas))
