#dengan metode Euclidean

import cv2
import math as m

def perolehFitur(img):
    citra = cv2.imread(img, 0)

    kontur, hireariki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

    kelilingObj = cv2.arcLength(kontur[0], True)
    luasObj = cv2.contourArea(kontur[0], False)
    x, y, w, h = cv2.boundingRect(kontur[0])

    #convexhull
    convex = cv2.convexHull(kontur[0])
    kelilingKonvex = cv2.arcLength(convex, True)
    luasKonvex = cv2.contourArea(convex, False)

    #fitur
    kebulatanBentuk = 4 * m.pi * luasObj / (kelilingObj * kelilingObj)

    if h > w:
        lebarObj = w
        panjangObj = h
    else :
        lebarObj = h
        panjangObj = w

    kerampinganBentuk = lebarObj / panjangObj
    konveksitas = kelilingKonvex / kelilingObj
    solidaritas = luasObj / luasKonvex

    #momen hu
    mom = cv2.moments(kontur[0])
    hu = cv2.HuMoments(mom)

    return kerampinganBentuk, kebulatanBentuk, konveksitas, solidaritas, hu

def jarakEuclidean(fx1, fx2, fx3, fx4, hux, fy1, fy2, fy3, fy4, huy):
    jarak = (fx1 - fy1) ** 2 + (fx2 - fy2) ** 2 + (fx3 - fy3) ** 2 + (fx4 - fy4) ** 2

    for i in range(0, 7):
        jarak = jarak + (hux[i] - huy[i]) ** 2

    jarak = m.sqrt(jarak)

    return jarak

#main
ftA1, ftA2, fiA3, fiA4, huA = perolehFitur("citra-biner/img/ghost.png")
ftB1, ftB2, fiB3, fiB4, huB = perolehFitur("citra-biner/img/ghost2.png")
ftC1, ftC2, fiC3, fiC4, huC = perolehFitur("citra-biner/img/ghost3.png")
ftD1, ftD2, fiD3, fiD4, huD = perolehFitur("citra-biner/img/ghost4.png")

jarakBA = jarakEuclidean(ftB1, ftB2, fiB3, fiB4, huB, ftA1, ftA2, fiA3, fiA4, huA)
jarakCA = jarakEuclidean(ftC1, ftC2, fiC3, fiC4, huC, ftA1, ftA2, fiA3, fiA4, huA)
jarakDA = jarakEuclidean(ftD1, ftD2, fiD3, fiD4, huD, ftA1, ftA2, fiA3, fiA4, huA)
jarakCB = jarakEuclidean(ftC1, ftC2, fiC3, fiC4, huC, ftB1, ftB2, fiB3, fiB4, huB)
jarakAA = jarakEuclidean(ftA1, ftA2, fiA3, fiA4, huA, ftA1, ftA2, fiA3, fiA4, huA)

print(f"g2 to g1: {jarakBA}")
print(f"g3 to g1: {jarakCA}")
print(f"g4 to g1: {jarakDA}")
print(f"g3 to g2: {jarakCB}")
print(f"g1 to g1: {jarakAA}")