import streamlit as st
import cv2
from detector import FireDetector
import tempfile
import numpy as np

st.set_page_config(page_title="Hệ thống Cảnh báo Cháy AI", layout="wide")
st.title("🔥 AI Fire Detection & Tracking Dashboard")

# 1. Khởi tạo detector
@st.cache_resource
def load_detector():
    return FireDetector("models/best.pt")

detector = load_detector()

# 2. Giao diện Sidebar
st.sidebar.header("Cấu hình")
conf = st.sidebar.slider("Độ nhạy (Confidence)", 0.1, 1.0, 0.4)
source_type = st.sidebar.radio("Nguồn đầu vào", ["Video File", "Webcam/IP Cam"])

# 3. Xử lý logic
uploaded_file = None
if source_type == "Video File":
    uploaded_file = st.file_uploader("Tải video lên...", type=['mp4', 'avi', 'mov'])

if st.sidebar.button("Bắt đầu chạy"):
    if source_type == "Video File" and uploaded_file:
        tfile = tempfile.NamedTemporaryFile(delete=False) 
        tfile.write(uploaded_file.read())
        cap = cv2.VideoCapture(tfile.name)
    else:
        cap = cv2.VideoCapture(0) # Mở webcam

    st_frame = st.empty()
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        
        # Nhận diện và Tracking
        results = detector.track_fire(frame, conf)
        
        # Vẽ kết quả lên frame
        res_plotted = results[0].plot()
        
        # Hiển thị lên giao diện
        st_frame.image(res_plotted, channels="BGR", use_container_width=True)
        
    cap.release()