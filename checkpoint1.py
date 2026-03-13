# importa a biblioteca principal do OpenCV
import cv2
import numpy as np
# define o caminho e a imagem onde o OpenCv vai encontrá-la
PATH = "figura26a.png"


# Lê a imagem
img = cv2.imread(PATH, cv2.IMREAD_GRAYSCALE)
img_blur = cv2.GaussianBlur(img, (15, 15), 0)

# CANNY
Canny = cv2.Canny(img, 100, 200)

# SOBEL
sobel_x_16 = cv2.Sobel(img_blur, ddepth=cv2.CV_16S, dx=1,dy=0, ksize=3)
sobel_x = cv2.convertScaleAbs(sobel_x_16)

sobel_y_16 = cv2.Sobel(img_blur, ddepth=cv2.CV_16S, dx=0, dy=1, ksize=3)
sobel_y = cv2.convertScaleAbs(sobel_y_16)
sobel_comb = cv2.addWeighted(sobel_x,0.5, sobel_y ,0.5, 0)

# LAPLACIANA
lap = cv2.Laplacian(img_blur, ddepth=cv2.CV_16S, ksize=3)
lap_abs = cv2.convertScaleAbs(lap)


# define uma janela de visualização
cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)
cv2.namedWindow("Canny", cv2.WINDOW_NORMAL)
cv2.namedWindow("Laplaciana", cv2.WINDOW_NORMAL)
cv2.namedWindow("Sobel", cv2.WINDOW_NORMAL)

# exibe a imagem na janela definida
cv2.imshow("Imagem", img)
cv2.imshow("Canny", Canny)
cv2.imshow("Laplaciana", lap_abs)
cv2.imshow("Sobel", sobel_comb)


# aguarda até uma tecla ser acionada
cv2.waitKey(0)
# encerra todas as janelas definidas até aqui
cv2.destroyAllWindows()