import cv2
import math as m

citra = cv2.imread("citra-biner/img/ghost.png", 0)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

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
rasioPembatasObj = luasObj / ( w * h)

print("Kebulatan bentuk: ", kebulatanBentuk)
print("Kerampingan bentuk: ", kerampinganBentuk)
print("Konveksitas bentuk: ", konveksitas)
print("Solidaritas bentuk: ", solidaritas)
print("Rasio pembatas objek: ", rasioPembatasObj)