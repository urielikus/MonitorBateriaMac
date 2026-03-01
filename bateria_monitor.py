import psutil       # librería para leer info del hardware: batería, CPU, memoria
import time
import subprocess   # para ejecutar comandos del sistema operativo

UMBRAL = 90         # porcentaje en el que se dispara la alerta
INTERVALO = 30      # segundos entre cada lectura de batería

def notificar(porcentaje):
    """Lanza una notificación visual nativa de macOS usando terminal-notifier."""
    mensaje = f"Batería al {porcentaje}%, desconecta el cargador"
    subprocess.run([
        "/opt/homebrew/bin/terminal-notifier",
        "-title", "Batería",
        "-message", mensaje,
        "-sound", "Basso",
        "-sender", "com.apple.Terminal"  # necesario para que macOS permita la notificación
    ])

def main():
    while True:
        bateria = psutil.sensors_battery()

        # si el sistema no reporta batería (raro pero posible), espera y reintenta
        if bateria is None:
            time.sleep(INTERVALO)
            continue

        conectada = bateria.power_plugged   # True si el cargador está conectado
        porcentaje = int(bateria.percent)   # porcentaje actual como entero

        # solo actúa si el cargador está conectado
        if conectada:
            if porcentaje >= UMBRAL:
                # imprime en rojo en terminal usando códigos ANSI
                print(f"\033[91mBatería al {porcentaje}%, desconecta el cargador\033[0m", flush=True)
                notificar(porcentaje)
            else:
                print(f"Cargando... {porcentaje}%", flush=True)

        time.sleep(INTERVALO)   # pausa antes de la siguiente lectura

if __name__ == "__main__":
    main()
