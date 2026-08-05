# server.spec

from PyInstaller.utils.hooks import (
    collect_all,
    collect_submodules,
    copy_metadata
)


block_cipher = None


# -------------------------------------------------
# Collect Streamlit
# -------------------------------------------------

streamlit_datas, streamlit_bins, streamlit_hidden = collect_all(
    "streamlit"
)


streamlit_metadata = copy_metadata(
    "streamlit"
)



# -------------------------------------------------
# Collect Pillow
# -------------------------------------------------

pillow_datas, pillow_bins, pillow_hidden = collect_all(
    "PIL"
)



# -------------------------------------------------
# Hidden imports
# -------------------------------------------------

hiddenimports = (

    streamlit_hidden

    + pillow_hidden

    + collect_submodules("streamlit")

    + collect_submodules("PIL")

    + [

        "streamlit.web.cli",
        "streamlit.runtime",
        "streamlit.runtime.scriptrunner",
        "streamlit.runtime.state",

        "PIL.Image",
        "PIL.ImageDraw",
        "PIL.ImageFont",

    ]
)



# -------------------------------------------------
# Analysis
# -------------------------------------------------

a = Analysis(

    [
        "server.py"
    ],


    pathex=[],


    binaries=

        streamlit_bins
        + pillow_bins,



    datas=[

        (
            r"C:\Users\ADMIN\Desktop\Emp-post-studio\app.py",
            "."
        ),

        (
            r"C:\Users\ADMIN\Desktop\Emp-post-studio\config.json",
            "."
        ),

        (
            r"C:\Users\ADMIN\Desktop\Emp-post-studio\assets",
            "assets"
        ),

        (
            r"C:\Users\ADMIN\Desktop\Emp-post-studio\templates",
            "templates"
        ),

        (
            r"C:\Users\ADMIN\Desktop\Emp-post-studio\src",
            "src"
        ),


    ]

    + streamlit_datas

    + streamlit_metadata

    + pillow_datas,



    hiddenimports=hiddenimports,


    hookspath=[],


    hooksconfig={},


    runtime_hooks=[],


    excludes=[],


    win_no_prefer_redirects=False,


    win_private_assemblies=False,


    cipher=block_cipher,

)



# -------------------------------------------------
# Python archive
# -------------------------------------------------

pyz = PYZ(

    a.pure,

    a.zipped_data,

    cipher=block_cipher

)



# -------------------------------------------------
# EXE
# -------------------------------------------------

exe = EXE(

    pyz,

    a.scripts,

    [],

    exclude_binaries=True,

    name="server",
    
    icon="icon.ico",

    debug=False,

    bootloader_ignore_signals=False,

    strip=False,

    upx=True,

    console=True,

)



# -------------------------------------------------
# Folder build
# -------------------------------------------------

coll = COLLECT(

    exe,

    a.binaries,

    a.datas,

    strip=False,

    upx=True,

    name="server",

)