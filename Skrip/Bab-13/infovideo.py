# Informasi video

import cv2

kameraVideo = cv2.VideoCapture(0)
if kameraVideo.isOpened():
    tinggi = kameraVideo.get(cv2.CAP_PROP_FRAME_HEIGHT)
    lebar = kameraVideo.get(cv2.CAP_PROP_FRAME_WIDTH)
    jumFrame = kameraVideo.get(cv2.CAP_PROP_FPS)
    
    print("Tinggi:", tinggi)
    print("Lebar :", lebar)
    print("Frame/detik :", jumFrame)
    
    # Akhiri
    kameraVideo.release()
else:
    print("Video gagal dibuka!")


cv2.destroyAllWindows()