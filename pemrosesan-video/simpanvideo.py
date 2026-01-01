import cv2

objVideo = cv2.VideoCapture(0)

if not objVideo.isOpened():
    print("Kamera tidak bisa diakses")
    exit()

#objek VideoWriter dan codec
codec = cv2.VideoWriter_fourcc(*"XVID")
objWriter = cv2.VideoWriter("Video/hasil.AVI", codec, 25.0, (640, 480))

tombolQditekan = False
while (objVideo.isOpened()):
    ret, frame = objVideo.read()
    frame = cv2.flip(frame, 1)
    frameCopy = frame.copy()

    #simpan
    objWriter.write(frameCopy)

    if ret == True:
        fps = objVideo.get(cv2.CAP_PROP_FPS)
        fps_txt = f"FPS {fps:.2f}"

        cv2.putText(frameCopy, fps_txt, (10, 30),cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 9))
        cv2.putText(frameCopy, 'Tekan q untuk keluar', (20, 22), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255))

        cv2.imshow("Video", frameCopy)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            tombolQditekan = True
            break
    else:
        break

print("Video sudah disimpan di Video/hasil.AVI")

#akhiri
objVideo.release()
objWriter.release()
cv2.destroyAllWindows()