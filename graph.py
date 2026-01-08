import cv2
from datetime import datetime
import matplotlib.pyplot as plt

# Open webcam (DShow avoids MSMF errors on Windows)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("❌ Cannot open camera. Check permissions or camera index.")
    exit()

# Load Haar Cascade classifiers
person_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_fullbody.xml")
face_cascade   = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Check if cascades loaded
if person_cascade.empty() or face_cascade.empty():
    print("❌ Error loading Haar cascade files.")
    exit()

print("Press 'q' to quit.")

# Store counts
timestamps = []
person_counts = []

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        print("Can't receive frame. Exiting...")
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect people/faces
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    # Count faces
    count = len(faces)

    # Save timestamp data
    timestamps.append(datetime.now().strftime("%H:%M:%S"))
    person_counts.append(count)

    # Draw detections
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Display count
    cv2.putText(frame, f"Person Count: {count}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    # Show video
    cv2.imshow("Webcam Person Detection", frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()

# Plot results
plt.figure(figsize=(10, 5))
plt.plot(timestamps, person_counts, marker='o')
plt.xticks(rotation=45, ha="right")
plt.xlabel("Time")
plt.ylabel("Person Count")
plt.title("Person Count Over Time")
plt.tight_layout()
plt.show()
