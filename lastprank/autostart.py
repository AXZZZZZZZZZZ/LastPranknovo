"""Liga/desliga o início automático do LastPrank junto com o PC."""
import os
import sys
from pathlib import Path

NAME = "LastPrank"


def _python_sem_console():
    """No Windows usa pythonw.exe para não abrir janela preta no boot."""
    exe = Path(sys.executable)
    pyw = exe.with_name("pythonw.exe")
    return str(pyw if pyw.exists() else exe)


def _comando():
    return [_python_sem_console(), "-m", "lastprank", "run"]


# ---------- Windows ----------
def _win(acao):
    import winreg

    chave = r"Software\Microsoft\Windows\CurrentVersion\Run"
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, chave, 0, winreg.KEY_ALL_ACCESS) as k:
        if acao == "on":
            cmd = " ".join(f'"{p}"' if " " in p else p for p in _comando())
            winreg.SetValueEx(k, NAME, 0, winreg.REG_SZ, cmd)
        elif acao == "off":
            try:
                winreg.DeleteValue(k, NAME)
            except FileNotFoundError:
                pass
        else:
            try:
                winreg.QueryValueEx(k, NAME)
                return True
            except FileNotFoundError:
                return False


# ---------- Linux ----------
def _linux_path():
    base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "autostart" / f"{NAME}.desktop"


def _linux(acao):
    p = _linux_path()
    if acao == "on":
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            "[Desktop Entry]\nType=Application\n"
            f"Name={NAME}\nExec={' '.join(_comando())}\n"
            "X-GNOME-Autostart-enabled=true\n"
        )
    elif acao == "off":
        if p.exists():
            p.unlink()
    else:
        return p.exists()


# ---------- macOS ----------
def _mac_path():
    return Path.home() / "Library" / "LaunchAgents" / "com.lastprank.plist"


def _mac(acao):
    p = _mac_path()
    if acao == "on":
        p.parent.mkdir(parents=True, exist_ok=True)
        args = "".join(f"<string>{a}</string>" for a in _comando())
        p.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<plist version="1.0"><dict>'
            "<key>Label</key><string>com.lastprank</string>"
            f"<key>ProgramArguments</key><array>{args}</array>"
            "<key>RunAtLoad</key><true/></dict></plist>"
        )
    elif acao == "off":
        if p.exists():
            p.unlink()
    else:
        return p.exists()


def _dispatch(acao):
    if sys.platform.startswith("win"):
        return _win(acao)
    if sys.platform == "darwin":
        return _mac(acao)
    return _linux(acao)


def ativar():
    _dispatch("on")


def desativar():
    _dispatch("off")


def ativo():
    return bool(_dispatch("status"))
