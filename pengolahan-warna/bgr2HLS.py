import cv2

citra = cv2.imread("citra-biner/img/ghost.png")

if not citra is None:
    hls  = cv2.cvtColor(citra, cv2.COLOR_BGR2HLS)

    #informasi piksel pojok kiri atas
    print(f"H: {hls[0, 0, 0]}, L: {hls[0, 0, 1]}, S: {hls[0, 0, 2]}")

    cv2.imshow("Hasil HLS", hls)
    cv2.waitKey(0)
    cv2.destroyAllWindows()