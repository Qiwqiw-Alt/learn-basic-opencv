# Pengaturan ukuran video

import cv2

kameraVideo = cv2.VideoCapture(0)
if not kameraVideo.isOpened():
    print("Kamera tidak dapat diakses")
    exit()

# Atur ukuran video
kameraVideo.set(cv2.CAP_PROP_FRAME_HEIGHT, 200)
kameraVideo.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    
while (True):
    # Ambil per kerangka
    ret, kerangkaAsal = kameraVideo.read()

    # Konversi ke skala akeabu-abuan
    kerangkaAbuAbu = cv2.cvtColor(kerangkaAsal, 
                                  cv2.COLOR_BGR2GRAY)

    # Tampilkan
    cv2.imshow('Kerangka asal', kerangkaAsal)
    cv2.imshow('Kerangka abu-abu', kerangkaAbuAbu)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Akhiri
kameraVideo.release()
cv2.destroyAllWindows()