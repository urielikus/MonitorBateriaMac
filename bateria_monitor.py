import psutil
import time
import subprocess

UMBRAL = 80
INTERVALO = 30

def notificar(porcentaje):
    mensaje = f"Batería al {porcentaje}%, desconecta el cargador"
    subprocess.run([
        "/opt/homebrew/bin/terminal-notifier",
        "-title", "Batería",
        "-message", mensaje,
        "-sound", "Basso",
	"-sender", "com.apple.Terminal"
    ])

def main():
    while True:
        bateria = psutil.sensors_battery()
        if bateria is None:
            time.sleep(INTERVALO)
            continue
        conectada = bateria.power_plugged
        porcentaje = int(bateria.percent)
        if conectada:
            if porcentaje >= UMBRAL:
                print(f"Batería al {porcentaje}%, desconecta el cargador", flush=True)
                notificar(porcentaje)
            else:
                print(f"Cargando... {porcentaje}%", flush=True)
        time.sleep(INTERVALO)

if __name__ == "__main__":
    main()
