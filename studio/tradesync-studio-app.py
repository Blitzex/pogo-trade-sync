#!/usr/bin/env python3
"""
TradeSync PG Studio — Native Linux Desktop Application (GTK3 + WebKit2 4.1)
Runs completely standalone without opening any external web browser.
Starts the local Studio + Vite HMR backend automatically and cleanly terminates both on window close.
"""
import os
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("WebKit2", "4.1")
from gi.repository import GLib, Gtk, WebKit2  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
STUDIO_SCRIPT = REPO_ROOT / "studio" / "studio-server.mjs"
ICON_PATH = REPO_ROOT / "public" / "favicon.png"
STUDIO_PORT = int(os.environ.get("TRADESYNC_STUDIO_PORT", "4177"))
STUDIO_URL = f"http://127.0.0.1:{STUDIO_PORT}"
HEALTH_URL = f"{STUDIO_URL}/api/health"


def is_studio_ready() -> bool:
    try:
        with urllib.request.urlopen(HEALTH_URL, timeout=0.6) as resp:
            return resp.status == 200
    except Exception:
        return False


def main() -> int:
    # Ensure node & npm are visible even when launched from a KDE .desktop shortcut
    extra_paths = [
        "/home/linuxbrew/.linuxbrew/bin",
        "/usr/local/bin",
        str(Path.home() / ".nvm/current/bin"),
        str(Path.home() / ".local/bin"),
    ]
    current_path = os.environ.get("PATH", "")
    os.environ["PATH"] = ":".join(extra_paths + [current_path])

    server_proc = None
    if not is_studio_ready():
        server_proc = subprocess.Popen(
            ["node", str(STUDIO_SCRIPT), "--no-open"],
            cwd=str(REPO_ROOT),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )

    win = Gtk.Window(title="TradeSync PG Studio")
    win.set_default_size(1440, 900)
    win.set_position(Gtk.WindowPosition.CENTER)
    if ICON_PATH.exists():
        try:
            win.set_icon_from_file(str(ICON_PATH))
        except Exception:
            pass

    settings = WebKit2.Settings()
    settings.set_enable_javascript(True)
    settings.set_enable_developer_extras(True)
    settings.set_javascript_can_access_clipboard(True)

    webview = WebKit2.WebView.new_with_settings(settings)
    webview.load_html(
        """
        <html><body style="margin:0;height:100vh;display:flex;align-items:center;justify-content:center;
          background:#0f1016;color:#eef1f8;font-family:Inter,sans-serif;flex-direction:column;gap:12px;">
          <div style="width:46px;height:46px;border-radius:14px;background:linear-gradient(135deg,#dc2646,#e5a93c);
            display:grid;place-items:center;font-weight:900;font-size:18px;">TS</div>
          <div style="font-size:16px;font-weight:800;">Iniciando TradeSync PG Studio...</div>
          <div style="font-size:12px;color:#939bb0;">Arrancando servidor visual local y vista previa en vivo</div>
        </body></html>
        """,
        STUDIO_URL,
    )
    win.add(webview)

    attempts = {"count": 0}

    def poll_backend():
        attempts["count"] += 1
        if is_studio_ready():
            webview.load_uri(STUDIO_URL)
            return False
        if attempts["count"] > 60:
            webview.load_html(
                """
                <html><body style="margin:0;height:100vh;display:flex;align-items:center;justify-content:center;
                  background:#0f1016;color:#fca5a5;font-family:Inter,sans-serif;flex-direction:column;gap:10px;">
                  <div style="font-size:16px;font-weight:800;">No se pudo arrancar el servidor local de Studio</div>
                  <div style="font-size:12px;color:#939bb0;">Comprueba que Node.js está disponible y vuelve a abrir TradeSync PG Studio.</div>
                </body></html>
                """,
                STUDIO_URL,
            )
            return False
        return True

    def shutdown_backend(*_args):
        if server_proc and server_proc.poll() is None:
            try:
                os.killpg(os.getpgid(server_proc.pid), signal.SIGTERM)
            except Exception:
                try:
                    server_proc.terminate()
                except Exception:
                    pass
        Gtk.main_quit()

    win.connect("destroy", shutdown_backend)
    GLib.timeout_add(250, poll_backend)
    win.show_all()

    try:
        Gtk.main()
    finally:
        if server_proc and server_proc.poll() is None:
            try:
                os.killpg(os.getpgid(server_proc.pid), signal.SIGTERM)
            except Exception:
                pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
