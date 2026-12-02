from pynput import keyboard
import time

# 1. Instanciamos el controlador para inyectar/lanzar inputs cuando quieras

def al_presionar(tecla):
    print("MARDITASEADEJA DE PRESIONARME")

def al_soltar(tecla):
    print("graxx")
# 2. Configuramos el listener en segundo plano (non-blocking)
# daemon=True asegura que el hilo no bloquee el cierre del programa principal
listener = keyboard.Listener(
    on_press=al_presionar,
    on_release=al_soltar,
    daemon=True
)

# Iniciamos la escucha en segundo plano
listener.start()
while True:
    time.sleep(1)
    print("chukapdoaljre")