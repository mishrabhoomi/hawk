<div align="center">

<img src="assets/HAWK-Logo.png" width="250">

## HAWK

**AI-Powered Smart Monitoring System for Human Presence Detection with Real-Time Email and WhatsApp Alerts**

*See Smarter. Respond Faster.*

</div>

## Why HAWK?

Inspired by the keen vision and rapid response of a hawk, **HAWK** is designed to intelligently monitor its surroundings and notify users the moment human activity is detected.

Unlike traditional surveillance systems that continuously record footage for later review, HAWK follows an event-driven approach. It focuses on detecting meaningful activity, capturing visual evidence, and delivering real-time notifications through **Email** (with the captured image attached) and **WhatsApp** (with detection details).

By combining Artificial Intelligence, Computer Vision, and automated notifications, HAWK provides a lightweight, practical, and efficient smart monitoring solution suitable for homes, offices, laboratories, and small-scale security applications.

## Overview

HAWK is a lightweight AI-powered smart monitoring system developed using **Python**, **YOLOv8**, and **OpenCV**. It continuously analyzes a live webcam feed to detect human presence in real time.

Whenever a person is detected, the system automatically captures an image, records the detection with the current date and time, sends the captured image through **Email**, and simultaneously delivers an instant **WhatsApp alert** containing the detection details.

Unlike conventional surveillance systems that continuously record footage and require manual review, HAWK adopts an event-driven monitoring approach. A configurable cooldown mechanism helps minimize repetitive notifications while ensuring that important activities are still reported.

This project was developed as part of my internship to explore the practical application of Artificial Intelligence, Computer Vision, and automated notification systems.

---

## Key Features

- Real-time human presence detection using YOLOv8
- Continuous live webcam monitoring
- Automatic image capture upon human detection
- Instant Email notifications with captured image attached
- Instant WhatsApp alerts containing detection information
- Cooldown-based notification mechanism to reduce repetitive alerts
- Automatic detection logging with timestamps
- Secure credential management using environment variables (`.env`)
- Lightweight, modular, and easy-to-understand implementation

---

## Built With

### Programming Language

- Python

### Computer Vision

- YOLOv8 (Ultralytics)
- OpenCV

### Notification Services

- Yagmail
- Twilio API

### Configuration Management

- Python Dotenv

### Version Control

- Git
- GitHub

---

## How It Works

1. HAWK continuously monitors the live webcam feed.
2. YOLOv8 processes every frame to identify human presence.
3. Once a person is detected:
   - A snapshot is automatically captured.
   - The detection is logged with the current date and time.
   - An **Email notification** with the captured image is sent.
   - A **WhatsApp alert** containing the detection details is delivered instantly.
4. The cooldown timer prevents repeated alerts within the configured interval while monitoring continues uninterrupted.

---

## Environment Setup

Before running the project, create a `.env` file in the project directory and configure the following environment variables:

```env
SENDER_EMAIL=your_email@gmail.com
APP_PASSWORD=your_gmail_app_password
RECEIVER_EMAIL=receiver_email@gmail.com

ACCOUNT_SID=your_twilio_account_sid
AUTH_TOKEN=your_twilio_auth_token

TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
RECEIVER_WHATSAPP_NUMBER=whatsapp:+91XXXXXXXXXX
```

These credentials are intentionally excluded from the repository to ensure sensitive information remains secure.

---

## Running the Project

🔹 **Clone the repository**

```bash
git clone https://github.com/mishrabhoomi/HAWK.git
```

🔹 **Navigate to the project directory**

```bash
cd HAWK
```

🔹 **Install the required dependencies**

```bash
pip install -r requirements.txt
```

🔹 **Run the application**

```bash
python smart_monitoring_system.py
```

---

## Project Structure

```text
HAWK/
│
├── smart_monitoring_system.py    # Main application containing the complete detection and notification system
├── requirements.txt             # List of required Python libraries
├── README.md                    # Project documentation
├── .gitignore                   # Git ignore rules
├── .env.example                 # Sample environment variable configuration
└── LICENSE                      # License information
```

> **Note:** Sensitive files such as `.env`, captured images, detection reports, and YOLO model weights are intentionally excluded from the repository using `.gitignore`.

---

## Author

**Bhoomi Mishra**

B.Tech Student | Python Developer | AI Enthusiast


---

## License

This project is developed for educational, learning, and demonstration purposes.
