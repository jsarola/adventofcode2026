import sys
import numpy as np

fitxer = open('input.all', 'r')

files = fitxer.readlines()

max = len(files[0].replace('\n', ''))

EMPTY = ' '
matrix = [[EMPTY for _ in range(max)] for _ in range(max)]

fila = 0
for line in files:
    linerepair = line.replace('\n', '')
    columna = 0
    for char in linerepair:
        matrix[fila][columna] = char
        columna = columna + 1
    fila = fila + 1

# print('matriu: ', matrix)

# I have the matrix in memory, now search squares efficently

quadrat = 0
for fila in range(max):
    for index1 in range(max):
        if matrix[fila][index1] == '#':
            # print('els primer #: ', index1, matrix[fila][index1])
            for index2 in range(index1+1,max):
                # print('els segon #: ', index2, ':', matrix[fila][index2])
                if matrix[fila][index2] == '#':                
                    if index2+fila-index1 < max:
                        if matrix[fila+index2-index1][index1] == '#' and matrix[fila+index2-index1][index2] == '#':
                            quadrat = quadrat + 1
                            print('els dos #: ', fila, ':', index1, '-', index2)

print('quadrats: ', quadrat)

