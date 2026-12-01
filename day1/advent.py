import sys

fitxer = open('input.all', 'r')

files = fitxer.readlines()

count = 0
increased = 0

taula = {}

for fila in files:
    if fila in taula:
        taula[fila] = taula[fila] + 1
    else:    
        taula[fila] =  1

sorted_taula = dict(sorted(taula.items(), key=lambda item: item[1], reverse=True))

valor0 = list(sorted_taula.keys())[0]
valor1 = list(sorted_taula.keys())[1]
valor2 = list(sorted_taula.keys())[2]

print('Max appears: ', (int(valor0) * int(valor1) * int(valor2)))

sorted_taula = dict(sorted(taula.items(), key=lambda item: item[1]))

valor0 = list(sorted_taula.keys())[0]
valor1 = list(sorted_taula.keys())[1]
valor2 = list(sorted_taula.keys())[2]

print('Less appears: ', (int(valor0) * int(valor1) * int(valor2)))