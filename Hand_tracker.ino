#include <Servo.h>

Servo pulgar;
Servo indice;
Servo medio;
Servo anular;
Servo menique;

String data = "";

void setup()
{
    Serial.begin(9600);

    // Pines de los servos
    pulgar.attach(3);
    indice.attach(5);
    medio.attach(6);
    anular.attach(9);
    menique.attach(10);

    // Posición inicial
    resetServos();
}

void loop()
{
    if (Serial.available())
    {
        data = Serial.readStringUntil('\n');
        data.trim();

        if (data.length() == 5)
        { // 5 dedos
            if (data[0] == '1')
                pulgar.write(0);
            else
                pulgar.write(90);
            if (data[1] == '1')
                indice.write(0);
            else
                indice.write(90);
            if (data[2] == '1')
                medio.write(0);
            else
                medio.write(90);
            if (data[3] == '1')
                anular.write(0);
            else
                anular.write(90);
            if (data[4] == '1')
                menique.write(0);
            else
                menique.write(90);
        }
    }
}

void resetServos()
{
    pulgar.write(90);
    indice.write(90);
    medio.write(90);
    anular.write(90);
    menique.write(90);
}