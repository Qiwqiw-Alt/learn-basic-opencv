import cv2

citra = cv2.imread("citra-biner/img/ghost.png")

if not citra is None:
    YCrCb = cv2.cvtColor(citra, cv2.COLOR_BGR2YCrCb)

    #piksel terkiri atas
    print(f"Y: {YCrCb[0, 0, 0]}, Cr: {YCrCb[0, 0, 1]}, Cb: {YCrCb[0, 0, 2]}")

    cv2.imshow("Hasil YCrCb", YCrCb)
    cv2.waitKey(0)