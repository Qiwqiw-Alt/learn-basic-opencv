import cv2

kameraLaptop = cv2.VideoCapture(0)
while(True):
    if kameraLaptop.isOpened():
        tinggi = kameraLaptop.get(cv2.CAP_PROP_FRAME_HEIGHT)
        lebar = kameraLaptop.get(cv2.CAP_PROP_FRAME_WIDTH)
        fps = kameraLaptop.get(cv2.CAP_PROP_FPS)

        print(f"Tinggi: {tinggi}")
        print(f"Lebar : {lebar}")
        print(f"FPS   : {fps}" ,end= '\n')

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else: 
        print("Video gagal dibuka!")
        break
kameraLaptop.release()
cv2.destroyAllWindows()