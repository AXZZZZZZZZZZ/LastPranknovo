"""Pegadinha em segundo plano: abre uma aba do Chrome a cada X segundos.
Não cria nenhuma janela do app."""
import os
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

# ---- Configuração ----
SITE = "https://piadahaha.com"
INTERVALO_SEG = 10  # abre uma aba a cada X segundos

PID_FILE = Path.home() / ".lastprank.pid"


def abrir_aba(url=SITE):
    """Abre uma nova aba no Chrome; se não achar o Chrome, usa o navegador padrão."""
    for nome in ("chrome", "google-chrome", "chromium"):
        try:
            webbrowser.get(nome).open_new_tab(url)
            return
        except webbrowser.Error:
            continue
    webbrowser.open_new_tab(url)


def _pid_e_nosso(pid):
    """Confere se o PID ainda é o processo do LastPrank (evita matar outro programa)."""
    try:
        if sys.platform.startswith("win"):
            out = subprocess.run(
                ["tasklist", "/FI", f"PID eq {pid}", "/FO", "CSV", "/NH"],
                capture_output=True, text=True,
            ).stdout.lower()
            return "python" in out
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().decode(errors="ignore")
        return "lastprank" in cmd
    except Exception:
        return False


def _pid_salvo():
    try:
        return int(PID_FILE.read_text().strip())
    except Exception:
        return None


def rodando():
    pid = _pid_salvo()
    return bool(pid) and pid != os.getpid() and _pid_e_nosso(pid)


def rodar():
    """Loop da pegadinha. Roda sem janela até ser parado."""
    if rodando():
        return
    PID_FILE.write_text(str(os.getpid()))
    try:
        while True:
            time.sleep(INTERVALO_SEG)
            abrir_aba()
    finally:
        try:
            PID_FILE.unlink()
        except OSError:
            pass


def parar():
    """Para a pegadinha que está rodando. Retorna True se parou algo."""
    pid = _pid_salvo()
    if not pid or not _pid_e_nosso(pid):
        try:
            PID_FILE.unlink()
        except OSError:
            pass
        return False
    if sys.platform.startswith("win"):
        subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)
    else:
        os.kill(pid, 15)
    try:
        PID_FILE.unlink()
    except OSError:
        pass
    return True
