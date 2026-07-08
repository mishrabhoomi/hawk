from ultralytics import YOLO
import cv2
import os
from datetime import datetime
import yagmail
import threading
import time
from twilio.rest import Client
from dotenv import load_dotenv
load_dotenv()
# ================= EMAIL SETTINGS =================
sender_email = os.getenv("SENDER_EMAIL")
app_password = os.getenv("APP_PASSWORD")
receiver_email = os.getenv("RECEIVER_EMAIL")
# ================= WHATSAPP SETTINGS =================
account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")

twilio_whatsapp_number = os.getenv("TWILIO_WHATSAPP_NUMBER")
receiver_whatsapp_number = os.getenv("RECEIVER_WHATSAPP_NUMBER")
# ====================================================

# Load YOLO Model
model = YOLO("yolov8n.pt")

# Open Webcam
camera = cv2.VideoCapture(0)

# Create image folder
os.makedirs("detected_images", exist_ok=True)

# Create report file
if not os.path.exists("detection_report.txt"):
    open("detection_report.txt", "w").close()

# Detection Counter
detection_id = 1

try:
    with open("detection_report.txt", "r") as file:
        detection_id = file.read().count("ID=") + 1
except:
    detection_id = 1

# ====================================================
# SMART NOTIFICATION SETTINGS
# ====================================================

cooldown_seconds = 60
last_notification_time = 0
def send_email(image_path, person_count):

    try:

        yag = yagmail.SMTP(
            sender_email,
            app_password
        )

        subject = "ALERT: Human Presence Detected"

        body = f"""
ALERT: Human Presence Detected

Human presence has been detected by the Smart Monitoring System.

Number of People Detected: {person_count}

Detection Date: {datetime.now().strftime('%d-%m-%Y')}
Detection Time: {datetime.now().strftime('%I:%M:%S %p')}

A captured image has been attached to this email for verification.
"""

        yag.send(
            to=receiver_email,
            subject=subject,
            contents=body,
            attachments=image_path
        )

        print("Email Sent Successfully!")

    except Exception as e:
        print("Email Error:", e)

# ================= WHATSAPP FUNCTION =================

def send_whatsapp(person_count):

    try:

        client = Client(
            account_sid,
            auth_token
        )

        client.messages.create(

            from_=twilio_whatsapp_number,

            body=f"""
🚨 ALERT: Human Presence Detected

Human presence has been detected by the Smart Monitoring System.

Number of People Detected: {person_count}

Detection Date: {datetime.now().strftime('%d-%m-%Y')}
Detection Time: {datetime.now().strftime('%I:%M:%S %p')}

A captured image has been sent to your registered email address for verification.
""",

            to=receiver_whatsapp_number
        )

        print("WhatsApp Sent Successfully!")

    except Exception as e:

        print("WhatsApp Error:", e)

# ================= MAIN LOOP =================

while True:

    success, frame = camera.read()

    if not success:
        break

    current_time = time.time()

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        verbose=False,
        imgsz=320
    )

    person_detected = False

    current_ids = set()

    if (
        len(results) > 0
        and results[0].boxes is not None
        and results[0].boxes.id is not None
    ):

        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids = results[0].boxes.id.int().cpu().tolist()
        classes = results[0].boxes.cls.int().cpu().tolist()

        for box, track_id, class_id in zip(
            boxes,
            ids,
            classes
        ):

            if model.names[class_id] != "person":
                continue

            person_detected = True

            current_ids.add(track_id)

            x1, y1, x2, y2 = map(int, box)

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                "Human Presence Detected",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

    # Number of people currently visible
    person_count = len(current_ids)
    send_notification = False

    if current_time - last_notification_time >= cooldown_seconds:

        if person_detected:
            send_notification = True

    # ================= SEND NOTIFICATION =================

    if send_notification:

        print("\n===== NOTIFICATION SENT =====")
        print("Current IDs:", current_ids)

        filename = datetime.now().strftime(
            "detected_images/person_%Y%m%d_%H%M%S.jpg"
        )

        cv2.imwrite(
            filename,
            frame
        )

        print("Image Saved:", filename)

        with open(
            "detection_report.txt",
            "a"
        ) as file:

            file.write(
                f"ID={detection_id}, "
                f"Date={datetime.now().strftime('%d-%m-%Y')}, "
                f"Time={datetime.now().strftime('%I:%M:%S %p')}, "
                f"People={person_count}, "
                f"Image={os.path.basename(filename)}\n"
            )

        print("Detection Report Updated!")

        detection_id += 1

        threading.Thread(
            target=send_email,
            args=(filename, person_count),
            daemon=True
        ).start()

        threading.Thread(
            target=send_whatsapp,
            args=(person_count,),
            daemon=True
        ).start()

        last_notification_time = current_time

    # ================= DISPLAY CAMERA =================

    cv2.imshow(
        "Smart Monitoring System",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ================= CLEANUP =================

camera.release()
cv2.destroyAllWindows()