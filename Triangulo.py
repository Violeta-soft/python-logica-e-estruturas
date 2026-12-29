# hipotenusa
import math
co=float(input('Digite largura de cateto oposto: '))
ca= float(input('Digite largura de cateto adjacente: '))
print('A largura de la hipotenusa é {}'.format((co**2 + ca**2)**0.5))
print('A hipotenusa é {}'.format(math.hypot(co, ca)))