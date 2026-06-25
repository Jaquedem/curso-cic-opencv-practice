import cv2

capturador = cv2.VideoCapture(0)

while True:
    ok,frame = capturador.read()
    if not ok:
        break
    frame = frame[:,::-1]
    cv2.imshow("ventana1",frame)

    tecla_pulsada = cv2.waitKey(1)&0xFF
    es_tecla_escape = tecla_pulsada==27
    es_tecla_enter = tecla_pulsada==13
    es_tecla_a = tecla_pulsada==ord("a")

    if es_tecla_escape:
        break

capturador.release()
cv2.destroyAllWindows()

#frame[h : w : c]

