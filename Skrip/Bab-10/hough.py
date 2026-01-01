# Pencarian lingkaran berwarna merah

import cv2
import numpy as np

citra = cv2.imread('bentukwarna.png')
if not citra is None:
    # Konversi ke HSV
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)
    
    batasRendahA = np.array([159, 20, 20])
    batasAtasA = np.array([179,255,255])
    
    batasRendahB = np.array([0, 20, 20])
    batasAtasB = np.array([20,255,255])
    
    # Peroleh cadar
    cadarA = cv2.inRange(hsv, batasRendahA, batasAtasA)
    cadarB = cv2.inRange(hsv, batasRendahB, batasAtasB)
    cadar = cadarA | cadarB
    
    # Pengaburan pada cadar
    cadar = cv2.GaussianBlur(cadar,(5,5), 0)
    
    # Deteksi dengan transformasi Hough
    dafLingkaran = cv2.HoughCircles(
        cadar, cv2.HOUGH_GRADIENT,
        1, 20, param1 = 50, param2 = 30, 
        minRadius = 0, maxRadius = 0)
    if dafLingkaran is None:
        print("Tidak ada lingkaran terdeteksi")
        exit()
        
    # Lakukan pembulatan    
    dafLingkaran = np.uint16(np.around(dafLingkaran))    
    
    # Gambar lingkaran 
    for (x, y, r) in dafLingkaran[0,:]:
        cv2.circle(citra, (x, y), r, 
                   (255, 255, 0), 2)
        cv2.circle(citra, (x, y), 3, 
                   (255, 255, 255), -1)

    cv2.imshow('Lingkaran merah', citra)
    
    cv2.waitKey()
    