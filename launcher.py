import os
import sys
import socket
import subprocess
import time

from PySide6.QtWidgets import QApplication, QFileDialog
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView

# -------------------------------------------------
# Base directory
# -------------------------------------------------

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PORT = 8501
server_process = None

# -------------------------------------------------
# Decide how to start Streamlit
# -------------------------------------------------

if getattr(sys, "frozen", False):
    SERVER_CMD = [
        os.path.join(BASE_DIR, "server.exe")
    ]
else:
    SERVER_CMD = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "app.py",
        "--server.headless=true",
        "--server.port=8501",
    ]


# -------------------------------------------------
# Check server
# -------------------------------------------------

def is_port_open(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


# -------------------------------------------------
# Start server
# -------------------------------------------------

def start_server():
    global server_process

    if getattr(sys, "frozen", False):
        if not os.path.exists(SERVER_CMD[0]):
            raise FileNotFoundError(
                f"server.exe not found:\n{SERVER_CMD[0]}"
            )

    if is_port_open(PORT):
        print("Server already running.")
        return

    print("Starting Streamlit server...")

    server_process = subprocess.Popen(
        SERVER_CMD,
        cwd=BASE_DIR,
        creationflags=subprocess.CREATE_NO_WINDOW,
    )

    for _ in range(60):
        if is_port_open(PORT):
            print("Server started.")
            return
        time.sleep(1)

    raise RuntimeError("Unable to start Streamlit server.")


# -------------------------------------------------
# Cleanup
# -------------------------------------------------

def cleanup():
    global server_process

    if server_process:
        try:
            server_process.terminate()
            server_process.wait(timeout=5)
        except Exception:
            try:
                server_process.kill()
            except Exception:
                pass


# -------------------------------------------------
# Main
# -------------------------------------------------

if __name__ == "__main__":

    os.environ["QTWEBENGINE_DISABLE_SANDBOX"] = "1"

    start_server()

    app = QApplication(sys.argv)

    window = QWebEngineView()
    window.setWindowTitle("Poster Studio")
    window.resize(1400, 900)

    profile = window.page().profile()

    def handle_download(download):
        print("=" * 60)
        print("DOWNLOAD REQUEST RECEIVED")
        print("Filename:", download.downloadFileName())
        print("Mime:", download.mimeType())
        print("=" * 60)

        filename, _ = QFileDialog.getSaveFileName(
            window,
            "Save File",
            download.downloadFileName(),
        )

        if filename:
            print("Saving:", filename)

            download.setDownloadDirectory(os.path.dirname(filename))
            download.setDownloadFileName(os.path.basename(filename))
            download.accept()
        else:
            print("Download cancelled")
            download.cancel()

    print("Connecting download signal...")
    profile.downloadRequested.connect(handle_download)
    print("Connected.")

    window.load(QUrl(f"http://127.0.0.1:{PORT}"))
    window.show()

    app.aboutToQuit.connect(cleanup)

    sys.exit(app.exec())