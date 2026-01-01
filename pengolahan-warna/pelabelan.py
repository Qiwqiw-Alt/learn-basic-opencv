import cv2
import numpy as np

def visualisasiWarna(citraBerlabel):
    #penggunaan label hue
    citraWarnaHue = np.uint8(179 * citraBerlabel / np.max(citraBerlabel))
    kanalLain = 255 * np.ones_like(citraWarnaHue)
    citraWarna = cv2.merge([citraWarnaHue, kanalLain, kanalLain])

    #konversi ke format bgr
    citraWarna = cv2.cvtColor(citraWarna, cv2.COLOR_HSV2BGR)

    #latar belakang dinolkan kembali
    citraWarna[citraWarnaHue == 0] = 0

    cv2.imshow("Citra berlabel", citraWarna)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

#main
citra = cv2.imread("transform-morfologis/img/bangun_datar-rbg.png", 0)
ambang, citra = cv2.threshold(citra, 127, 255, cv2.THRESH_BINARY)
jumObjek, citraBerlabel = cv2.connectedComponents(citra)
visualisasiWarna(citraBerlabel)