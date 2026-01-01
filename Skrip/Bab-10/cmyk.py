# Konversi RGB ke CMYK dan sebaliknya

import cv2

SKALA_CMYK = 255

def rgbKeCmyk(r, g, b):
    if (r == 0) and (g == 0) and (b == 0):
        # warna hitam
        return 0, 0, 0, SKALA_CMYK

    # RGB [0,255] -> CMY [0,1]
    c = 1 - r / 255.0
    m = 1 - g / 255.0
    y = 1 - b / 255.0

    # Peroleh C, M, Y, K
    k = min(c, m, y)
    c = (c - k) 
    m = (m - k) 
    y = (y - k) 
    
    # Penyekalaan ke jangkauan [0, SKALA_CMYK]
    return int(c * SKALA_CMYK + .5), \
           int(m * SKALA_CMYK + .5), \
           int(y * SKALA_CMYK + .5), \
           int(k * SKALA_CMYK + .5)

def cmykKeRgb(c, m, y, k):
    r = 255 * (1.0 - (c + k) / float(SKALA_CMYK))
    g = 255 * (1.0 - (m + k) / float(SKALA_CMYK))
    b = 255 * (1.0 - (y + k) / float(SKALA_CMYK))
    return int(r + .5), int(g + .5), int(b + .5)
    
# ----------------------------------
# Program utama

c, m, y, k = rgbKeCmyk(172, 215, 170)
print("C = ", c)
print("M = ", m)
print("Y = ", y)
print("K = ", k)

r, g, b = cmykKeRgb(c, m, y, k)
print("R = ", r)
print("G = ", g)
print("B = ", b)




