from pynput import keyboard
import time

# 1. Instanciamos el controlador para inyectar/lanzar inputs cuando quieras
controlador = keyboard.Controller()

def al_presionar(tecla):
    try:
        print(f"Tecla presionada: {tecla.char}")
    except AttributeError:
        print(f"Tecla especial presionada: {tecla}")

def al_soltar(tecla):
    # Ejemplo: Si presionas la tecla Escape, detenemos el listener
    if tecla == keyboard.Key.esc:
        print("Saliendo del listener...")
        return False

# 2. Configuramos el listener en segundo plano (non-blocking)
# daemon=True asegura que el hilo no bloquee el cierre del programa principal
listener = keyboard.Listener(
    on_press=al_presionar,
    on_release=al_soltar,
    daemon=True
)

# Iniciamos la escucha en segundo plano
listener.start()

print("Listener activo en segundo plano. El flujo principal sigue libre.")
print("Escribe algo o presiona ESC para salir. Simularemos una escritura en 3 segundos...")

# 3. Tu flujo principal sigue corriendo de manera independiente
time.sleep(3)

print("\n--- Inyectando inputs artificiales ---")
controlador.type("¡Hola desde el controlador!")
controlador.press(keyboard.Key.space)
controlador.release(keyboard.Key.space)

# Mantenemos el script principal vivo mientras el listener trabaja
listener.join()