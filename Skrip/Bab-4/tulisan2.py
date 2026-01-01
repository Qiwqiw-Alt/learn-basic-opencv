# Contoh putText()

import cv2

citra = cv2.imread('baboon.png')

# Buat tulisan              
font = cv2.FONT_HERSHEY_SCRIPT_COMPLEX + \
       cv2.FONT_ITALIC
cv2.putText(citra, 'Baboon', (10, 500), 
            font, 4, (0, 0, 0), 5)
                        
# Tampilkan citra
cv2.imshow('Hasil', citra)

cv2.waitKey(0)        
                
                 
        
        
           
    