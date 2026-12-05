import streamlit as st
import cv2
import numpy as np
from ultralytics import YOLO
import os
import torch
from collections import defaultdict

st.title("🚦 Smart Traffic Management System")
st.header("Real-Time Vehicle Detection & Traffic Control")
st.write("Upload a video to detect vehicles, count them, identify types, and manage traffic signals dynamically.")

os.makedirs("temp", exist_ok=True)

@st.cache_resource
def load_model():
    try:
        return YOLO('yolov8n.pt')   
    except Exception as e:
        st.error(f"Error loading YOLO model: {e}")
        return None

model = load_model()


VEHICLE_THRESHOLD_RED = 20  
VEHICLE_THRESHOLD_YELLOW = 10  

LINE_Y_POSITION = 400  
counted_vehicles = set()
tracked_vehicles = {}
vehicle_type_counts = defaultdict(int)

def control_traffic(vehicle_count):
    """Determines traffic light status based on vehicle count."""
    if vehicle_count > VEHICLE_THRESHOLD_RED:
        return "🔴 Red Light (High Traffic)"
    elif vehicle_count > VEHICLE_THRESHOLD_YELLOW:
        return "🟡 Yellow Light (Moderate Traffic)"
    else:
        return "🟢 Green Light (Low Traffic)"

def process_video_realtime(video_path):
    """Processes video frame by frame for real-time detection."""
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        st.error(f"Error opening video file: {video_path}")
        return None
    
    frame_display = st.empty()
    FRAME_SKIP = 2  
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_number = int(cap.get(cv2.CAP_PROP_POS_FRAMES))

        if frame_number % FRAME_SKIP != 0:
            continue  

        frame = cv2.resize(frame, (640, 480))  
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = model.track(rgb_frame, device='cuda' if torch.cuda.is_available() else 'cpu', persist=True, conf=0.45, iou=0.45)

        vehicle_classes = {2: "Car", 3: "Motorcycle", 5: "Bus", 7: "Truck"}
        
        for result in results:
            if result.boxes is None:
                continue  

            for box in result.boxes:
                cls = int(box.cls)
                track_id = int(box.id) if box.id is not None else None
                if cls in vehicle_classes and track_id is not None:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    center_x = (x1 + x2) // 2
                    center_y = (y1 + y2) // 2
                    
                    # Track vehicle movement direction
                    if track_id in tracked_vehicles:
                        prev_y = tracked_vehicles[track_id]
                        if prev_y < LINE_Y_POSITION and center_y >= LINE_Y_POSITION and track_id not in counted_vehicles:
                            counted_vehicles.add(track_id)  
                            vehicle_type_counts[vehicle_classes[cls]] += 1
                    tracked_vehicles[track_id] = center_y
                    
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(frame, f"{vehicle_classes[cls]} ID:{track_id}", (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

        
        cv2.line(frame, (0, LINE_Y_POSITION), (frame.shape[1], LINE_Y_POSITION), (0, 0, 255), 2)
        
        frame_display.image(frame, channels="BGR", use_container_width=True)

    cap.release()
    st.success("Video processing complete!")

   
    st.subheader("🚗 Final Vehicle Summary")
    total_vehicle_count = len(counted_vehicles)
    st.write(f"**Total Vehicles Crossed Line:** {total_vehicle_count}")
    st.write("**Vehicle Type Counts:**")
    for vehicle_type, count in vehicle_type_counts.items():
        st.write(f"- {vehicle_type}: {count}")
    
    
    traffic_signal = control_traffic(total_vehicle_count)
    st.subheader("🚦 Traffic Signal Status")
    st.write(traffic_signal)

st.sidebar.header("Upload File")
uploaded_file = st.sidebar.file_uploader("Choose a video", 
                                         type=["mp4", "avi", "mov", "mkv"])

if uploaded_file is not None:
    input_path = os.path.join("temp", uploaded_file.name)
    with open(input_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.markdown('<div class="output-box">Processing...</div>', unsafe_allow_html=True)
    
    with st.spinner("Processing..."):
        if uploaded_file.type.startswith("video"):
            process_video_realtime(input_path)