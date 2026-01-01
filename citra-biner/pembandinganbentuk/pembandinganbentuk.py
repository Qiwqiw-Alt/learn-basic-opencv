import cv2

g1 = cv2.imread("citra-biner/img/ghost.png", 0)
g2 = cv2.imread("citra-biner/img/ghost2.png", 0)
g3 = cv2.imread("citra-biner/img/ghost3.png", 0)
g4 = cv2.imread("citra-biner/img/ghost4.png", 0)


jarakA = cv2.matchShapes(g2, g1, cv2.CONTOURS_MATCH_I1, 0)
jarakB = cv2.matchShapes(g3, g1, cv2.CONTOURS_MATCH_I1, 0)
jarakC = cv2.matchShapes(g4, g1, cv2.CONTOURS_MATCH_I1, 0)
jarakD = cv2.matchShapes(g3, g2, cv2.CONTOURS_MATCH_I1, 0)
jarakE = cv2.matchShapes(g1, g1, cv2.CONTOURS_MATCH_I1, 0)

print("g2 to g1: ", jarakA)
print("g3 to g1: ", jarakB)
print("g4 to g1: ", jarakC)
print("g3 to g2: ", jarakD)
print("g1 to g1: ", jarakE)