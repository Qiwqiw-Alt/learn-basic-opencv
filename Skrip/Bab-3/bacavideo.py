# Pembacaan dari berkas video

import cv2

objVideo = cv2.VideoCapture("akuarium.avi")
if not objVideo.isOpened():
    print("Berkas video tidak dapat diakses")
    exit()

tombolQDitekan = False
while (objVideo.isOpened()):
    # Ambil per kerangka
    ret, kerangka = objVideo.read()

    # Tampilkan
    if ret == True:
        cv2.putText(kerangka, "Tekan q untuk keluar", 
                        (20, 22), 
                        cv2.FONT_HERSHEY_PLAIN, 2, 
                        (255, 255, 255))    
        cv2.imshow('Video', kerangka)
    
        if cv2.waitKey(1) & 0xFF == ord("q"):
           tombolQDitekan = True
           break
    else:
        break    

# Cek q ditekan atau tidak
if not tombolQDitekan:
    cv2.waitKey(0)

# Akhiri
objVideo.release()
cv2.destroyAllWindows()