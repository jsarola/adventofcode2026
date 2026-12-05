import sys
import numpy as np

fitxer = open('input.test', 'r')

files = fitxer.readlines()

impressions = 0

for line in files:
    linerepair = line.replace('\n', '')
    freq = {}
    for char in linerepair:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    print('freq: ', len(freq))
        

    
print('impressions: ', impressions)

