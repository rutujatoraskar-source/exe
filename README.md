# 🖼️ Emp Post Studio

Emp Post Studio is a desktop application for generating professional employee posters for organizations. It allows users to quickly create Birthday, Work Anniversary, and Welcome posters using customizable templates and an easy-to-use interface.

The application is built with **Python**, **Streamlit**, and **PySide6**, and can be packaged into a standalone Windows desktop application.

---

## ✨ Features

- 🎂 Employee Birthday Posters
- 🎉 Employee Work Anniversary Posters
- 👋 Employee Welcome Posters (1–10 Employees)
- 🖼️ Automatic Background Removal
- 🔍 Live Poster Preview
- 🎨 Adjustable Photo Position & Zoom
- 📝 Customizable Name & Designation
- 💾 High-Quality PNG Export
- 🖥️ Desktop Application Support
- ⚡ Local Execution (No Internet Required)

---

## 📁 Project Structure

```text
Emp-post-studio/
│
├── assets/                 # Icons and images
├── templates/              # Poster templates
├── src/                    # Poster generation logic
├── app.py                  # Streamlit application
├── launcher.py             # Desktop launcher
├── config.json             # Application configuration
├── installer.iss           # Inno Setup installer
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Emp-post-studio.git

cd Emp-post-studio
```

---

### Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

or

```bash
python launcher.py
```

---

## 🏗️ Build Desktop Application

### Build Streamlit Server

```bash
pyinstaller server.spec --clean
```

### Build Desktop Launcher

```bash
pyinstaller launcher.spec --clean
```

The generated files will be available in:

```text
dist/server/
```

---

## 📦 Create Windows Installer

Compile the installer using **Inno Setup**.

```text
installer.iss
```

The installer will be generated inside:

```text
Installer/
```

---

## 🛠️ Technologies Used

- Python 3.11
- Streamlit
- PySide6
- Pillow (PIL)
- NumPy
- PyInstaller
- Inno Setup

---

## 📸 Supported Posters

- Employee Birthday
- Employee Anniversary
- Employee Welcome (1–10 Employees)

---

## ⚙️ Configuration

All template settings are stored in:

```text
config.json
```

You can customize:

- Template Paths
- Photo Position
- Font Size
- Font Color
- Logo
- Text Alignment
- Output Size

without modifying the source code.

---

Built with ❤️ using Python, Streamlit, and PySide6. 


echo "# exe" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/rutujatoraskar-source/exe.git
git push -u origin main 
