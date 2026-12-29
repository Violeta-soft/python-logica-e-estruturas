# Quantos apartamentos tem um condomínio
b = int(input('Quantos blocos o condomínio tem: '))
p = int(input('Quantos andares o condomínio tem: '))
a=int(input('Quantos apartamentos tem um andar: '))

AB = p*a
CA = b*AB
print('O condomínio tem {} apartamentos'.format(CA))

