# Battery Monitor

Script en Python que monitorea la batería de una MacBook y lanza una alerta visual 
cuando el porcentaje llega al 90% mientras el cargador está conectado.

## ¿Por qué existe esto?

Cargar la batería al 100% constantemente degrada su capacidad con el tiempo. 
Este script avisa cuando llegar al 90% para desconectar el cargador y prolongar 
la vida útil de la batería.

## Requisitos

- macOS
- Python 3
- [psutil](https://pypi.org/project/psutil/)
- [terminal-notifier](https://github.com/julienXX/terminal-notifier)

## Instalación

**1. Crear el virtual environment e instalar psutil:**
\```bash
python3 -m venv ~/venv-bateria
source ~/venv-bateria/bin/activate
pip install psutil
\```

**2. Instalar terminal-notifier:**
\```bash
brew install terminal-notifier
\```

**3. Registrar el servicio con launchd para que arranque automáticamente:**
\```bash
cp com.urielvillalobos.bateria.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.urielvillalobos.bateria.plist
\```

## Configuración

Puedes ajustar dos variables al inicio del script según tus preferencias:

- `UMBRAL`: porcentaje en el que se dispara la alerta (default: 90)
- `INTERVALO`: segundos entre cada lectura de batería (default: 30)

## Logs

El script genera dos archivos de log en `/tmp/`:

- `bateria_monitor.log`: salida normal con el porcentaje actual
- `bateria_monitor_err.log`: errores en caso de falla
