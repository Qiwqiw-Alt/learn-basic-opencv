# Pembacaan dari berkas video
#    Versi yang bisa melakukan pengulangan

import cv2

objVideo = cv2.VideoCapture("akuarium.avi")

tombolQDitekan = False
while (tombolQDitekan == False):
  objVideo.open("akuarium.avi")  # Buka berkas video
  if not objVideo.isOpened():
      print("Berkas video tidak dapat diakses")
      exit()

  while (objVideo.isOpened()):
    # Ambil per kerangka
    ret, kerangka = objVideo.read()

    # qqTampilkan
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

# Akhiri
objVideo.release()
cv2.destroyAllWindows()