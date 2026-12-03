import numpy as np
import time

H, W = 15, 30
GENS = 50

field = np.random.randint(0, 2, size=(H, W))

for gen in range(GENS):
    print('\n\n\nКадр', gen)
    chars = np.where(field == 1, '@ ', '  ')
    for row in chars:
        print(''.join(row))

    n = np.zeros((H, W))
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0:
                continue
            shifted = np.roll(field, dy, axis=0)
            shifted = np.roll(shifted, dx, axis=1)
            n += shifted

    born = (field == 0) & (n == 3)
    stay = (field == 1) & ((n == 2) | (n == 3))
    field = (born | stay).astype(int)

    time.sleep(1)