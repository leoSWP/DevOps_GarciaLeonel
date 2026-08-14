import cv2

# Nombre de la imagen original
nombre_imagen = "Daft-Punk-1.jpg"

# Cargar la imagen
imagen = cv2.imread(nombre_imagen)

# Verificar que la imagen se haya cargado correctamente
if imagen is None:
    print("Error: no se pudo cargar la imagen.")
    exit()

# Convertir la imagen a escala de grises
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

# Detectar los bordes utilizando Canny
bordes = cv2.Canny(gris, 100, 200)

# Guardar el resultado
cv2.imwrite("result_GL.png", bordes)

# Mostrar las imágenes
cv2.imshow("Imagen original", imagen)
cv2.imshow("Bordes", bordes)

print("Los bordes fueron detectados correctamente.")
print("Resultado guardado como: resultado_bordes.png")

# Esperar una tecla
cv2.waitKey(0)

# Cerrar las ventanas
cv2.destroyAllWindows()