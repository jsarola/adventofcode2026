import sys

fitxer = open('input.test', 'r')

moviments = fitxer.readlines()

colors = {}
colors['r'] = 0
colors['o'] = 1
colors['y'] = 2
colors['g'] = 3
colors['b'] = 4
colors['v'] = 5

matriu = [6,1,2,3,4,5],[5,6,1,2,3,4],[4,5,6,1,2,3],[3,4,5,6,1,2],[2,3,4,5,6,1],[1,2,3,4,5,6]

# print('Matriu: ', matriu[5])

# red (r) -> 1
# orange (o) -> 2
# yellow (y) -> 3
# green (g) -> 4
# blue (b) -> 5
# violet (v) -> 6

last = 'r'
suma = 0
for char in moviments[0]:
    # print('moviment: ', last, '-', char, '-', matriu[colors[last]][colors[char]] )
    suma = suma + matriu[colors[last]][colors[char]]
    last = char

print ('Suma: ', suma)


last = 'r'
suma = 0
triar = []

for i, char in enumerate(moviments[0]):
    print('index: ', i)
    if i < 2:
        triar.append(matriu[colors[last]][colors[char]])
        print('triar,', triar)
    else:
        triar.append(matriu[colors[last]][colors[char]])
        triar.sort(reverse=True)
        print('ordenar,', triar)
        suma = suma + triar[0]
        triar.remove(triar[0])

    print ('Suma: ', suma)