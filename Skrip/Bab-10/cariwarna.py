# Pencarian warna biru

import cv2
import numpy as np

citra = cv2.imread('bentukwarna.png')
if not citra is None:
    # Konversi ke HSV
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)
    
    batasRendah = np.array([100, 20, 20])
    batasAtas = np.array([140, 255, 255])
    
    # Peroleh bagian yang berwarna biru
    cadar = cv2.inRange(hsv, batasRendah, batasAtas)
    
    # Kenakan operasi and terhadap citra asli
    hasil = cv2.bitwise_and(citra, citra, mask = cadar)
    
    cv2.imshow('Citra asli', citra)
    cv2.imshow('Cadar', cadar)
    cv2.imshow('Citra hasil', hasil)
    
    cv2.waitKey()
    
