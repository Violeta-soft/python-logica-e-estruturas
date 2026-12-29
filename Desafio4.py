# mostrar que tipo primitivo es lo que digitas
n= input('Digite alguma coisa: ')
if(n.isnumeric()):
  print('é um numero')
else:
  if(n.isalpha() == True):
      print('é alfabeto')
  else:
      print ('é outra coisa')