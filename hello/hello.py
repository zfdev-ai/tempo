import subprocess
import time
from datetime import datetime

print("Ciao! Il container 'hello' è partito.")

# Controllo se la GPU è visibile dentro il container
try:
    risultato = subprocess.run(["nvidia-smi"], capture_output=True, text=True)
    print(risultato.stdout)
    if risultato.returncode != 0:
        print("nvidia-smi ha restituito un errore:")
        print(risultato.stderr)
except FileNotFoundError:
    print("nvidia-smi non trovato: la GPU NON è visibile dentro il container")

# Ciclo infinito: tiene vivo il container e scrive nei log ogni minuto
while True:
    print(f"sono vivo - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    time.sleep(60)
