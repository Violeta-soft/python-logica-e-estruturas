# raiz quadrada
import math                    #         : importa toda la libreria
# from math import sqrt, floor, ceil          #importa solo esas dos de la libreria
n= float((input('Digite un valo r: ')))
r= math.sqrt(n)
print('A raiz quadrada de {} é {}'.format(n, r))
print('A raiz de {} é {}'.format(n, math.ceil(r)))           # redondea para arriba siempre
print('A raiz de {} é {}'.format(n, math.floor(r) ))        # redondea para abajo
print('A raiz quadrada de {} é {:.2f} '.format(n, r))       # redondea a 2 digitos después de la coma
