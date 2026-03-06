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
img_filtrada = cv2.blur(img, (3,3))
#img_eq = cv2.equalizeHist(img)
img_clahe = clahe.apply(img)
img_mediana = cv2.medianBlur(img, 3)
img_gauss = cv2.GaussianBlur(img, ksize=(7,7), sigmaX= 1.5, sigmaY= 1.5)

# define uma janela de visualização
cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem normalizada", cv2.WINDOW_NORMAL)
#cv2.namedWindow("Imagem equalizada", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem histogramica", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem mediana", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem filtrada", cv2.WINDOW_NORMAL)
cv2.namedWindow("Imagem Passa-Baixa", cv2.WINDOW_NORMAL)

# exibe a imagem na janela definida
cv2.imshow("Imagem", img)
cv2.imshow("Imagem normalizada", img_negativa)
#cv2.imshow("Imagem equalizada", img_eq)
cv2.imshow("Imagem histogramica", img_clahe)
cv2.imshow("Imagem mediana", img_mediana)
cv2.imshow("Imagem filtrada", img_filtrada)
cv2.imshow("Imagem Passa-Baixa", img_gauss)
# aguarda até uma tecla ser acionada
cv2.waitKey(0)
# encerra todas as janelas definidas até aqui
cv2.destroyAllWindows()