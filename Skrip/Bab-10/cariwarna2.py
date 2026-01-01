# Pencarian warna merah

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
    
    # Peroleh bagian yang berwarna merah
    cadarA = cv2.inRange(hsv, batasRendahA, batasAtasA)
    cadarB = cv2.inRange(hsv, batasRendahB, batasAtasB)
    cadar = cadarA | cadarB
    
    # Kenakan operasi and terhadap citra asli
    hasil = cv2.bitwise_and(citra, citra, mask = cadar)
    
    cv2.imshow('Citra asli', citra)
    cv2.imshow('Cadar', cadar)
    cv2.imshow('Citra hasil', hasil)
    
    cv2.waitKey(0)
    
