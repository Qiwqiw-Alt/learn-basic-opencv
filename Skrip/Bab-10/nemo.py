# Segmentasi Nemo

import cv2
import numpy as np

citra = cv2.imread(
    '800px-Clown_fish_in_the_Andaman_Coral_Reef.jpg')
if not citra is None:
    # Konversi ke HSV
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)
    
    oranyeMuda = np.array([2, 128, 128])
    oranyeGelap = np.array([20, 255, 255])
    
    putihMuda = np.array([0, 0, 160])
    putihGelap = np.array([179, 255, 255])
    
    # Peroleh bagian yang berwarna merah
    cadarA = cv2.inRange(hsv, oranyeMuda, oranyeGelap)
    cadarB = cv2.inRange(hsv, putihMuda, putihGelap)
    cadar = cadarA | cadarB
    
    # Kenakan operasi and terhadap citra asli
    hasil = cv2.bitwise_and(citra, citra, mask = cadar)
    
    cv2.imshow('Citra asli', citra)
    cv2.imshow('Citra hasil', hasil)
    
    cv2.waitKey()
    
