
# 🚨 AI Based Camera Tampering

**AI Based Camera Tampering** is a camera-enabled AI system designed to **detect any physical tampering of a camera in real-time**. Using computer vision and YOLO-based detection, it monitors video feeds for situations like camera being covered, objects coming too close, or sudden camera movement, and highlights them with alerts.

---

## ✨ Features

* 🎥 Real-time video monitoring (webcam)
* 🧠 **YOLOv8-based detection** for identifying people/objects
* 🔶 Detects **camera covered**, **object too close**, and **camera moved** events
* ⏸️ Highlights alerts directly on the video feed
* 🖼️ Outputs saved to **outputd/** folder
* ⚡ Lightweight and easy to run on standard machines

---

## 🗂️ Project Structure

```
AI-Based-Camera-Tampering/
│
├── camertampering.py      # Main detection script
├── yolov8n.pt             # Trained YOLOv8 model
├── outputd/               # Folder containing processed videos/screenshots
└── README.md              # Project documentation
```

---

## 🛠️ Technologies Used

* **Python 3.x**
* **OpenCV** – video capture & display
* **Ultralytics YOLOv8** – object detection
* **NumPy** – array processing

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/AI-Based-Camera-Tampering.git
cd AI-Based-Camera-Tampering
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install opencv-python ultralytics numpy
```

> ⚠️ Note: Make sure you have the **trained YOLOv8 model (`yolov8n.pt`)** in the folder.

---

## ▶️ How to Run

### 1️⃣ Run Detection Script

```bash
python camertampering.py
```

* Change `cap = cv2.VideoCapture(0)` to another camera index or video file if needed
* Alerts are displayed directly on the video feed for tampering events
* Press **ESC** to exit

### 2️⃣ Outputs

* All processed video frames / snapshots can be saved into **outputd/** for review

---

## 🖼️ Detection Workflow

```
Video Feed → YOLOv8 Detection → Tampering Check
            → Camera Covered / Object Too Close / Camera Moved
            → Draw Alerts on Frame → Display / Save Output
```

---

## 🚀 Future Enhancements

* Real-time alert notifications via **SMS / Email / App**
* Integration with **CCTV networks for live monitoring**
* Multi-camera tampering detection
* Add more **tampering types** (e.g., zoom, rotation)
* AI-assisted **camera security dashboard**

---

## 👩‍💻 Author

**Sangareshwari A**  
AI Engineer | Computer Vision | Surveillance Systems

---

## ⭐ Support

If you like this project, please ⭐ star the repository!

---

## 📜 License

This project is intended for **educational, research, and safety-focused prototyping**.
