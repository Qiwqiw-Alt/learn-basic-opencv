# Momen ternormalisasi

import cv2
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
mom = cv2.moments(kontur[0])
nu20 = mom["nu20"]
nu11 = mom["nu11"]
nu02 = mom["nu02"]
nu30 = mom["nu30"]
nu21 = mom["nu21"]
nu12 = mom["nu12"]
nu03 = mom["nu03"]

print("nu20 =", nu20)
print("nu11 =", nu11)
print("nu02 =", nu02)
print("nu30 =", nu30)
print("nu21 =", nu21)
print("nu12 =", nu12)
print("nu03 =", nu03)
    
