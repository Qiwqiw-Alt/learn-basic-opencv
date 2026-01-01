import cv2

objVideo = cv2.VideoCapture("Video/akuarium.AVI")
                                                      
tombolQDitekan = False
while(tombolQDitekan == False):
    objVideo.open("Video/hasil.AVI")
    if not objVideo.isOpened():
        print("Berkas video ra onok")
        exit()
    
    while (objVideo.isOpened()):
        ret, frame = objVideo.read()
        #tampilkan
        if ret == True:
            cv2.putText(frame, 'Tekan q untuk keluar', (20, 22), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255))
            cv2.imshow("video", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                tombolQDitekan = True
                break
        else:
            break

#akhiri
objVideo.release()
cv2.destroyAllWindows()