#Orden
import random

n1 = str(input('Digite nome primeiro aluno '))
n2 = str(input('Digite nome segundo aluno '))
n3 = str(input('Digite nome terceiro aluno '))
n4 = str(input('Digite nome quarto aluno '))

lista= [ n1, n2, n3, n4]
random.shuffle(lista)
print(lista)

