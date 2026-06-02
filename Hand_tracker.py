import cv2
import mediapipe as mp
import serial
import time


# Cambia COM7 por el puerto del Arduino o del Bluetooth HC-05
arduino = serial.Serial('COM7', 9600, timeout=1)
time.sleep(2)  # Esperar que la conexión se estabilice

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

# Inicializar MediaPipe
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Voltear y convertir colores
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)
    finger_state = [0, 0, 0, 0, 0]  # Pulgar a meñique

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            lm = hand_landmarks.landmark

            # Coordenadas y lógica básica de dedos
            # Pulgar (comparar eje X)
            if lm[4].x < lm[3].x:
                finger_state[0] = 1
            # Índice
            if lm[8].y < lm[6].y:
                finger_state[1] = 1
            # Medio
            if lm[12].y < lm[10].y:
                finger_state[2] = 1
            # Anular
            if lm[16].y < lm[14].y:
                finger_state[3] = 1
            # Meñique
            if lm[20].y < lm[18].y:
                finger_state[4] = 1

            mp_drawing.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        # Crear cadena tipo '10110'
        data = ''.join(str(bit) for bit in finger_state) + '\n'
        print("Dedos:", data.strip())

        # Enviar por serial (a Arduino o HC-05)
        arduino.write(data.encode())

    cv2.imshow("Hand Tracker", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC para salir
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()