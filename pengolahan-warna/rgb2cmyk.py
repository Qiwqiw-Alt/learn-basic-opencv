import cv2

SKALA_CMYK = 255

def rgb2CMYK(r, g, b):
    if (r == 0) and (g == 0) and (b == 0):
        return 0, 0, 0, SKALA_CMYK
    
    #rgb to cmy
    c = 1 - r / 255.0
    m = 1 - g / 255.0
    y = 1 - b / 255.0

    #cmy to cmyk
    k = min(c, m, y)
    c = (c - k)
    m = (m - k)
    y = (y - k)

    return int(c * SKALA_CMYK + .5), int(m * SKALA_CMYK + .5), int(y * SKALA_CMYK + .5), int(k * SKALA_CMYK + .5)

def cmyk2RGB(c, m, y, k):
    r = 255 * (1.0 - (c + k) / float(SKALA_CMYK))
    g = 255 * (1.0 - (m + k) / float(SKALA_CMYK))
    b = 255 * (1.0 - (y + k) / float(SKALA_CMYK))
    return int(r + .5), int(g + .5), int(b + .5)

c, m, y, k = rgb2CMYK(172, 215, 170)
print(f"c: {c}")
print(f"m: {m}")
print(f"y: {y}")
print(f"k: {k}")

r, g, b = cmyk2RGB(c, m, y, k)
print(f"r: {r}")
print(f"g: {g}")
print(f"b: {b}")