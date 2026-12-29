# Ângulos
import math
a = int(input('Digite valor do ângulo: '))
print('O valor do seno é {:.1f}'.format(math.sin(math.radians(a))), end = '')
print('O valor do coseno é {:.1f}'.format(math.cos(math.radians(a))), end ='')
print('O valor de tangente é´{:.2f}'.format(math.tan(math.radians(a))))