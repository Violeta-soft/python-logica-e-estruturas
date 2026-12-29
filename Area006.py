# calcule o área de uma pared e a quantidade de tinta necessária para pintá-la, 1 litro = 2 m2
l= float(input('qual é a largura da pared '))
a= float(input('Qual é a altura da pared '))
print('A pared tem {} m2. '.format(l*a), end= '')
print('A quantidade de tinta necessária é {}'.format((l*a)/2))