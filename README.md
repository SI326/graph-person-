# 📷 Real-Time Person Detection Using OpenCV

This project performs real-time person counting using face detection with a webcam. It uses OpenCV Haar Cascade classifiers to detect faces, displays the live count on the video feed, and plots the person count over time using Matplotlib.

## 🚀 Features

- Real-time webcam video capture
- Face-based person detection using Haar Cascades
- Live person count display
- Timestamp-based tracking
- Graph visualization of person count over time
- Error handling for camera and model loading

## 🛠️ Technologies Used

- Python
- OpenCV
- Matplotlib
- Datetime

## 📁 Project Structure

opencv/
├── app.py
├── README.md
├── requirements.txt

## 📦 Installation

1. Clone the repository
   git clone https://github.com/SI326/opencv.git
   cd opencv

2. Install dependencies
   pip install -r requirements.txt

   OR

   pip install opencv-python matplotlib

## ▶️ How to Run

python app.py

## ⌨️ Controls

- Press 'q' to quit the webcam window

## 📊 Output

- Live webcam feed with face detection
- Real-time person count on screen
- Final line graph showing person count over time

## ⚠️ Notes

- This project uses face detection, not full-body detection
- Detection accuracy depends on lighting and camera quality
- Haar Cascades are lightweight but less accurate than deep learning models

## 🔮 Future Enhancements

- Deep learning-based detection (YOLO / SSD)
- Full-body person detection
- Data export to CSV or database
- Web deployment using Flask or FastAPI

## 👨‍💻 Author

SI326  
GitHub: https://github.com/SI326

## 📜 License

MIT License
