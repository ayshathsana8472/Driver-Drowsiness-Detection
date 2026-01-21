# 🚗💤 Driver Drowsiness Detection System

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Face%20Mesh-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

> **A real-time safety system that guards against driver fatigue using advanced computer vision.**

---

## 🌟 Key Features

*   **👁️ Real-Time Monitoring**: Continuously analyzes driver's eyes via webcam.
*   **📉 Smart Detection**: Uses **Eye Aspect Ratio (EAR)** to precisely detect drowsiness.
*   **🔊 Instant Alerts**: Triggers a loud alarm 🚨 when fatigue is detected.
*   **💻 Modern Dashboard**: Clean, dark-themed UI built with **Tkinter**.
*   **⚡ High Performance**: Powered by **MediaPipe** for lightweight and fast face mesh detection.

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Language** | 🐍 **Python** | Core logic and application structure. |
| **Vision** | 👁️ **OpenCV** | Image processing and camera feed handling. |
| **AI Model** | 📐 **MediaPipe** | High-fidelity face landmark detection (468 points). |
| **GUI** | 🖥️ **Tkinter** | User-friendly dashboard interface. |
| **Audio** | 🔊 **Winsound** | System beep for meaningful alerts. |

---

## 📥 Installation

Get the system running in seconds!

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/ayshathsana8472/Driver-Drowsiness-Detection.git
cd Driver-Drowsiness-Detection
```

### 2️⃣ Install Dependencies
Make sure you have Python installed, then run:
```bash
pip install opencv-python mediapipe pillow
```
*(Note: `winsound` is built-in on Windows)*

---

## 🚀 Usage

### 1️⃣ Run the Application
Execute the main script to launch the dashboard:
```bash
python app.py
```

### 2️⃣ Controls
*   **🟢 Start Monitoring**: Begins the camera feed and detection algorithm.
*   **🔴 Stop Monitoring**: Pauses the detection.
*   **🚪 Exit**: Closes the application.

---

## 📂 Project Structure

```bash
📦 Driver Drowsiness Detection
 ┣ 📜 app.py           # 🚀 Main entry point
 ┣ 📜 detector.py      # 🧠 Drowsiness detection logic (EAR calculation)
 ┗ 📜 ui.py            # 🎨 Dashboard Interface (Tkinter)
```

---

## ⚙️ How It Works

1.  **Face Mesh**: MediaPipe detects 468 face landmarks.
2.  **Eye Coordinates**: We extract coordinates for the **Left** and **Right** eyes.
3.  **EAR Calculation**: The **Eye Aspect Ratio** is calculated to determine openness.
    *   *EAR > Threshold*: Eyes Open (User Awake 😃)
    *   *EAR < Threshold*: Eyes Closed (User Drowsy 😴)
4.  **Alert**: If eyes remain closed for `FRAME_LIMIT` frames, the **ALARM** 🚨 sounds!

---

<div align="center">

**Stay Awake, Stay Safe!** 🛣️✨

</div>
