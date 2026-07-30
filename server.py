import os
import sys


# -------------------------------------------------
# Streamlit offline settings
# -------------------------------------------------

os.environ["STREAMLIT_GLOBAL_DEVELOPMENT_MODE"] = "false"


import streamlit.web.cli as stcli



# -------------------------------------------------
# Base directory
# -------------------------------------------------

if getattr(sys, "frozen", False):

    # Running as server.exe
    BASE_DIR = os.path.dirname(
        sys.executable
    )

else:

    # Running as python server.py
    BASE_DIR = os.path.dirname(
        os.path.abspath(__file__)
    )



# -------------------------------------------------
# Find app.py
# -------------------------------------------------

APP_FILE = os.path.join(
    BASE_DIR,
    "app.py"
)


# PyInstaller internal folder fallback
if not os.path.exists(APP_FILE):

    if hasattr(sys, "_MEIPASS"):

        APP_FILE = os.path.join(
            sys._MEIPASS,
            "app.py"
        )



# -------------------------------------------------
# Validate app
# -------------------------------------------------

if not os.path.exists(APP_FILE):

    raise FileNotFoundError(
        f"Streamlit app not found:\n{APP_FILE}"
    )



# -------------------------------------------------
# Start Streamlit
# -------------------------------------------------

if __name__ == "__main__":


    sys.argv = [

        "streamlit",

        "run",

        APP_FILE,


        "--server.port",
        "8501",


        "--server.address",
        "127.0.0.1",


        "--server.headless",
        "true",


        "--server.fileWatcherType",
        "none",


        "--browser.gatherUsageStats",
        "false",
    ]


    sys.exit(
        stcli.main()
    )