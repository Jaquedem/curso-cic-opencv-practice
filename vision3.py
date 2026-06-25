import cv2
import numpy as np

capturador = cv2.VideoCapture(0)

while True:
    ok,frame = capturador.read()
    if not ok:
        break
    
    frame = np.ascontiguousarray(frame[:, ::-1])

    alto, ancho, canales = frame.shape

    inicio1 = (0, 0)
    fin1 = (int(ancho / 2) , int(alto / 2))
    fin2 = (int(ancho) , int(alto))
    fin3 = (int(-alto), int(ancho))
    fin4 = (int(alto), int(-ancho))

    color_azul = (255, 0, 0)
    color_verde = (0, 255, 0)
    color_rojo = (0, 0, 255)
    grosor = 3

    cv2.line(frame, inicio1, fin1, color_azul, grosor, cv2.LINE_AA)
    cv2.line(frame, fin1, fin2,  color_rojo, grosor, cv2.LINE_AA)
    cv2.line(frame, fin1, fin3,  color_verde, grosor, cv2.LINE_AA)
    cv2.line(frame, fin1, fin4,  color_verde, grosor, cv2.LINE_AA)
    
    mostrar_texto = False
    if mostrar_texto:
            cv2.putText(frame, "blablablabla", fin1, cv2.FONT_HERSHEY_COMPLEX, 1, color_verde, grosor, cv2.LINE_AA)

    cv2.imshow("ventana1",frame)

    tecla_pulsada = cv2.waitKey(1)&0xFF
    es_tecla_escape = tecla_pulsada==27
    es_tecla_enter = tecla_pulsada==13
    es_tecla_a = (tecla_pulsada == ord("a") or tecla_pulsada == ord("A"))

    if es_tecla_a:
        mostrar_texto = True
    
    if es_tecla_enter:
        mostrar_texto = False

    if es_tecla_escape:
        break

capturador.release()
cv2.destroyAllWindows()
