# importa a biblioteca principal do OpenCV
import cv2
import numpy as np
# define o caminho e a imagem onde o OpenCv vai encontr´a-la
PATH = "imco78.jpg"

clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(75,75)
)

# Lê a imagem
img = cv2.imread(PATH, cv2.IMREAD_GRAYSCALE)
img_normalizada = img.astype(np.float32) / 255.0
img_gamma = 1 * np.power(img_normalizada, 0.5)
img_gamma = np.clip(img_gamma *255,0,255).astype(np.uint8)
img_negativa = cv2.bitwise_not(img)
img_eq = cv2.equalizeHist(img)
img_clahe = clahe.apply(img)
img_mediana = cv2.medianBlur(img, 3)
# define uma janela de visualiza¸c˜ao
cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem normalizada", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem equalizada", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem histogramica", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem mediana", cv2.WINDOW_NORMAL)
# exibe a imagem na janela definida
cv2.imshow("Imagem", img)
cv2.imshow("Imagem normalizada", img_negativa)
cv2.imshow("Imagem equalizada", img_eq)
cv2.imshow("Imagem histogramica", img_clahe)
cv2.imshow("Imagem mediana", img_mediana)
# aguarda até uma tecla ser acionada
cv2.waitKey(0)
# encerra todas as janelas definidas at´e aqui
cv2.destroyAllWindows()