# Vertex Presence – Smart Student Attendance System

## Overview

Vertex Presence is a smart student attendance management system that combines web technologies with computer vision to support classroom attendance workflows.

The project integrates a Python-based YOLOv8 detection service with a web application for managing students, teachers, classes, subjects and attendance records.

## Key Features

- YOLOv8-based person detection using webcam input.
- Person counting and headcount estimation.
- Real-time detection count served through a Python HTTP service.
- Student and teacher account management.
- Class and subject management.
- Attendance recording and reporting.
- SQLite database integration.
- RFID simulation component.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Next.js 14, React, TypeScript |
| Computer Vision | Python, OpenCV, Ultralytics YOLOv8 |
| Backend | Next.js API routes, Python HTTP service |
| Database | SQLite, better-sqlite3 |
| Development | Node.js, pnpm |

## Computer Vision Workflow

1. Webcam input is accessed by the Python detection service.
2. YOLOv8 processes the incoming frames.
3. The model detects people in the frame.
4. The application calculates a person count.
5. The Python service exposes the count through an HTTP endpoint.
6. The web application retrieves the count through its API.

**Note:** The current standard YOLOv8 model detects people, not individual heads. The project uses person detection for headcount estimation.

## Project Structure

The repository contains the web application, Python detection scripts, configuration files and supporting documentation.

Key Python scripts:

- `webcam_detection.py`
- `yolo_headcount.py`
- `yolo_headcount_api.py`

## Getting Started

### Prerequisites

- Node.js
- pnpm
- Python 3
- Webcam
- Required Python packages

### Run the Web Application

```bash
pnpm install
pnpm dev
```

### Run the Computer Vision Service

Install the required Python dependencies and start the appropriate detection script.

Refer to `QUICKSTART.md` and `HOW_TO_RUN.txt` for project-specific instructions.

## Future Improvements

- Evaluate person-detection accuracy in crowded classrooms.
- Improve detection under different lighting conditions.
- Integrate attendance workflows more closely with detection results.
- Explore head-specific detection models.
- Improve system reliability and performance.

## Author

**Ishika Malik**  
B.Tech Computer Science and Engineering – Data Science  
Chandigarh University

GitHub: https://github.com/ishika9626

## Project Repository

https://github.com/ishika9626/vertex
