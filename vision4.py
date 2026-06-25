import cv2
import numpy as np

capturador = cv2.VideoCapture(0)

while True:
    ok,frame = capturador.read()
    if not ok:
        break
    
    frame = np.ascontiguousarray(frame[:, ::-1])
    
    face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    frame_grises = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces =  face_cascade.detectMultiScale(frame_grises, 1.3, 5)

    for x, y, w, h in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 255), 2)

    #alto, ancho, canales = frame.shape
    #...

    cv2.imshow("ventana1",frame)

    tecla_pulsada = cv2.waitKey(1)&0xFF
    es_tecla_escape = tecla_pulsada==27
    es_tecla_enter = tecla_pulsada==13
    es_tecla_a = (tecla_pulsada == ord("a") or tecla_pulsada == ord("A"))

    if es_tecla_escape:
        break

capturador.release()
cv2.destroyAllWindows()