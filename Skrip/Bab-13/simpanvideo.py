# Penyimpanan video

import cv2

# Objek VideoCapture
objVideo = cv2.VideoCapture(0)
if not objVideo.isOpened():
    print("Kamera tidak dapat diakses")
    exit()

# Objek VideoWriter dan Codec
codec = cv2.VideoWriter_fourcc(*'XVID')
objWriter = cv2.VideoWriter("hasil.mp4", codec, 
                            25.0, (640, 480))

tombolQDitekan = False
while (objVideo.isOpened()):
    # Ambil per kerangka
    ret, kerangka = objVideo.read()
    kerangkaSalinan = kerangka.copy()
    
    # Simpan
    objWriter.write(kerangka)

    # Tampilkan
    if ret == True:
        cv2.putText(kerangkaSalinan, 
                    "Tekan q untuk keluar", 
                    (20, 22), 
                    cv2.FONT_HERSHEY_PLAIN, 2, 
                    (255, 255, 255))    
        cv2.imshow('Video', kerangkaSalinan)
    
        if cv2.waitKey(1) & 0xFF == ord("q"):
           tombolQDitekan = True
           break
    else:
        break    

print("Video sudah disimpan di hasil.avi")
# Akhiri
objVideo.release()
objWriter.release()
cv2.destroyAllWindows()