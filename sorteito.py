#sorteio
import random
n1= str(input('Digite nome do primeiro aluno: '))
n2= str(input ('Digite nome do segundo aluno: '))
n3= str(input('Digite nome do terceiro aluno: '))
n4= str(input('Digite nome do quarto aluno: '))
'''
r = random.randint(1,4)

if r == 1:
    print('Ganho {}'.format(n1))
elif   r==2:
    print('Ganho {}'.format(n2))
elif    r== 3:
    print('Ganho {}'.format(n3))
else:
    print('Ganho {}'.format(n4)) 

'''

lista = [n1, n2, n3, n4]
g = random.choice(lista)
print('Ganho {}'.format(g))

