# Smart Traffic Management System using YOLOv8

## Project Overview

The **Smart Traffic Management System** is a computer vision-based
application developed using Python and YOLOv8. It detects and tracks
vehicles from uploaded traffic videos, counts vehicles, and displays
traffic conditions based on the number of vehicles detected.

The application uses Streamlit to provide a simple user interface for
uploading videos and viewing vehicle detection results.

## Features

-   Upload traffic videos for vehicle detection.
-   Detect cars, motorcycles, buses, and trucks.
-   Track vehicles using unique tracking IDs.
-   Count vehicles when they cross a predefined detection line.
-   Display vehicle counts by category.
-   Monitor traffic conditions based on vehicle count.
-   Display traffic status using Red, Yellow, and Green indicators.

## Technologies Used

-   **Python** -- Main programming language
-   **YOLOv8** -- Vehicle detection and tracking
-   **OpenCV** -- Video processing and frame handling
-   **Streamlit** -- Web application interface
-   **Pandas** -- Data handling
-   **Matplotlib** -- Visualization

## Project Structure

``` text
Smart-Traffic-Management/
│
├── yolo_application.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── detection.png
    ├── vehicle_count.png
    └── traffic_status.png
```

*Note: Replace the screenshot filenames with your actual image
filenames.*

## Installation and Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/YOUR_USERNAME/Smart-Traffic-Management.git
```

### 2. Navigate to the Project Folder

``` bash
cd Smart-Traffic-Management
```

### 3. Create a Virtual Environment

``` bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

``` bash
venv\Scripts\activate
```

### 5. Install Dependencies

``` bash
pip install -r requirements.txt
```

### 6. Run the Application

``` bash
streamlit run yolo_application.py
```

The application will open in your browser.

## Traffic Status Logic

The application displays traffic status based on the vehicle count:

  Vehicle Count   Traffic Status
  --------------- ----------------
  0--10           Green
  11--20          Yellow
  Above 20        Red

## Vehicle Tracking and Counting

YOLOv8 is used to detect vehicles in video frames. The application
tracks detected vehicles using unique IDs and counts a vehicle when it
crosses a predefined line. This helps prevent the same tracked vehicle
from being counted repeatedly.

## Important Note

This project is a video-based traffic monitoring application. Traffic
signal status is displayed by the software based on vehicle count. It
does not control physical traffic lights or require external IoT
hardware.

## Author

**Hari Bala**

B.Tech -- Information Technology
