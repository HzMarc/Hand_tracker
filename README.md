# Hand Tracker & Robotic Hand Controller

Este repositorio contiene el código fuente para un sistema de control de una **Mano Robótica** a través de **Visión por Computadora**. El proyecto utiliza una cámara web para detectar los movimientos de tu mano en tiempo real y replica esos movimientos en una mano robótica equipada con servomotores.

## Estructura del Proyecto

El proyecto se divide en dos componentes principales:

1. **`Hand_tracker.py`**: Script en Python que utiliza Inteligencia Artificial (MediaPipe) para detectar la mano y determinar qué dedos están abiertos o cerrados.
2. **`Hand_tracker.ino`** (`mano_robotica.ino`): Código para Arduino que recibe la información de los dedos y controla 5 servomotores correspondientes a cada dedo de la mano robótica.

---

## Requisitos y Tecnologías

### Software
* **Python 3.x**
  * `opencv-python` (cv2)
  * `mediapipe`
  * `pyserial`
* **Arduino IDE** (para cargar el código a la placa)

### Hardware
* Una placa **Arduino** (ej. Arduino Uno, Nano, Mega).
* **5 Servomotores** (ej. SG90 o MG995).
* Módulo Bluetooth HC-05 (Opcional, si se desea conexión inalámbrica) o Cable USB.
* Una **Cámara Web**.
* Una estructura de Mano Robótica (impresa en 3D o fabricada).

---

## ¿Cómo funciona?

El funcionamiento del sistema se puede explicar a través del siguiente flujo de trabajo. A continuación, se detalla el proceso utilizando imágenes de referencia del proyecto:

### 1. Detección y Seguimiento (Computer Vision)
<img width="970" height="600" alt="Detección de la Mano" src="https://github.com/user-attachments/assets/9a7a3a72-8720-4549-96c2-b8bc83508ad5" />

El script de Python utiliza **MediaPipe** para rastrear 21 puntos de referencia (landmarks) en la mano. A través de la lógica de coordenadas (ejes X e Y), el algoritmo determina si cada dedo está extendido (1) o contraído (0).

### 2. Procesamiento y Comunicación
<img width="1306" height="1600" alt="Procesamiento de datos" src="https://github.com/user-attachments/assets/585effd5-b1a7-4dcb-b47c-6799a8195d7f" />

Una vez que se obtiene el estado de los 5 dedos (Pulgar, Índice, Medio, Anular, Meñique), se genera una cadena de texto (por ejemplo, `10110`). Esta cadena se envía a través de comunicación Serial (COM port) hacia el Arduino.

### 3. Recepción en Arduino y Control
<img width="1268" height="1600" alt="Circuito y Arduino" src="https://github.com/user-attachments/assets/8a2f0c39-8ed4-4f14-a0d4-6b839988f391" />

El Arduino está a la escucha en el puerto Serial (a 9600 baudios). Cuando recibe la cadena de 5 caracteres, la procesa y determina qué servomotor debe moverse.

### 4. Movimiento de la Mano Robótica
<img width="1298" height="1600" alt="Mano Robótica en Acción" src="https://github.com/user-attachments/assets/cf081a70-bd3f-4b08-94f2-c618cf2172e8" />

* **`1` (Dedo extendido):** El servo se mueve a la posición de 0°.
* **`0` (Dedo contraído):** El servo se mueve a la posición de 90°.

Los servos están conectados a los pines PWM del Arduino:
- Pulgar: Pin 3
- Índice: Pin 5
- Medio: Pin 6
- Anular: Pin 9
- Meñique: Pin 10

---

## Configuración y Uso

### Paso 1: Configurar el Arduino
1. Abre el archivo `Hand_tracker.ino` en el Arduino IDE.
2. Conecta tus servos a los pines indicados (3, 5, 6, 9, 10).
3. Conecta tu Arduino al PC y anota el puerto COM asignado.
4. Sube el código a la placa Arduino.

### Paso 2: Configurar Python
1. Instala las dependencias necesarias abriendo tu terminal y ejecutando:
   ```bash
   pip install opencv-python mediapipe pyserial
   ```
2. Abre el archivo `Hand_tracker.py`.
3. En la línea 8, modifica `'COM7'` por el puerto COM que se le asignó a tu Arduino o Bluetooth:
   ```python
   arduino = serial.Serial('COM7', 9600, timeout=1)
   ```
4. Ejecuta el script:
   ```bash
   python Hand_tracker.py
   ```
5. ¡Coloca tu mano frente a la cámara y verás cómo la mano robótica imita tus movimientos! Para salir del programa, presiona la tecla `ESC`.

---

## Notas Adicionales
* **Estabilización:** El script de Python tiene un `time.sleep(2)` al inicio para permitir que la conexión serial con el Arduino o el módulo Bluetooth se estabilice antes de enviar datos.
* **Calibración de Servos:** Dependiendo de la estructura física de tu mano robótica, es posible que necesites ajustar los ángulos de los servos (0° y 90°) en el archivo `.ino` para evitar forzar los motores o romper los hilos tensores.

---
*Proyecto de Robótica y Visión Computacional*
