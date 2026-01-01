# Contoh untuk mendapatkan 
#    sejumlah fitur objek

import cv2
import math
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

kelilingObjek = cv2.arcLength(kontur[0], True)
luasObjek = cv2.contourArea(kontur[0], False)
x, y, lebar, tinggi = cv2.boundingRect(kontur[0])
  
# Peroleh convex hull
convex = cv2.convexHull(kontur[0])   
kelilingKonveks = cv2.arcLength(convex, True)
luasKonveks = cv2.contourArea(convex, False)

# Hitung berbagai fitur
kebulatanBentuk = 4 * math.pi * \
    luasObjek / (kelilingObjek * kelilingObjek)
    
if tinggi > lebar:
   lebarObjek = lebar
   panjangObjek = tinggi
else:
   lebarObjek = tinggi
   panjangObjek = lebar   

kerampinganBentuk = lebarObjek / panjangObjek
konveksitas = kelilingKonveks / kelilingObjek
soliditas = luasObjek / luasKonveks

rasioPembatasObjek = luasObjek / (lebar * tinggi)
   
print("Kebulatan bentuk     =", kebulatanBentuk)
print("Kerampingan bentuk   =", kerampinganBentuk)
print("Konveksitas bentuk   =", konveksitas)
print("Soliditas bentuk     =", soliditas)
print("Rasio pembatas objek =", rasioPembatasObjek)