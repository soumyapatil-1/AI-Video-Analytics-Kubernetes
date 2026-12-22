# AI Video Analytics with Kubernetes Auto-Scaling

<p align="center">
  <b>AI-Powered Object Detection and Video Processing Platform</b>
</p>

## 1. Project Overview

AI Video Analytics is a web-based application designed to detect and analyze objects in uploaded videos using Artificial Intelligence.

The application uses YOLOv8 for object detection, OpenCV for frame processing, and FFmpeg for video encoding. Flask provides the web interface, while Docker and Kubernetes are used for containerization and orchestration.

Kubernetes Horizontal Pod Autoscaler (HPA) enables automatic scaling of application Pods based on CPU utilization, while Persistent Volume Claims (PVC) provide persistent storage for uploaded and processed videos.

## 2. Application Dashboard

The application provides a web-based dashboard where users can upload videos and start AI-powered object detection.

<img width="1917" height="956" alt="01_Project_Dashboard" src="https://github.com/user-attachments/assets/857d8d47-4329-4f92-aa24-5e527dcbfbed" />


## 3. Key Features

- Video upload through a Flask web interface.
- Support for MP4, AVI, MOV, and MKV formats.
- AI-based object detection using YOLOv8.
- Frame extraction and processing using OpenCV.
- Object detection counts and processing statistics.
- Annotated processed video generation.
- FFmpeg-based video encoding.
- Docker-based application containerization.
- Kubernetes deployment and management.
- CPU-based Horizontal Pod Autoscaling.
- Persistent storage using Kubernetes PVC.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| YOLOv8 | AI object detection |
| OpenCV | Video processing |
| FFmpeg | Video encoding |
| HTML | Webpage structure |
| CSS | Dashboard styling |
| JavaScript | Frontend interactions |
| Docker | Containerization |
| Kubernetes | Container orchestration |
| HPA | Automatic Pod scaling |
| PVC | Persistent storage |

## 5. System Architecture

The application follows this processing workflow:

1. User uploads a video through the web dashboard.
2. Flask receives and stores the uploaded video.
3. OpenCV reads the video frame by frame.
4. YOLOv8 detects objects in individual frames.
5. Detection annotations are added to the frames.
6. FFmpeg converts the generated video into MP4 format.
7. Detection counts and processed video are displayed to the user.
8. Kubernetes manages application deployment, scaling, and storage.

## 6. Object Detection and Video Processing

YOLOv8 is used to identify objects in video frames. OpenCV handles frame reading and writing, while FFmpeg performs final video encoding.

<img width="1906" height="916" alt="Screenshot 2026-12-22 003252" src="https://github.com/user-attachments/assets/bdcfd999-d374-4eec-bc81-95f31ec0a374" />
<img width="1907" height="967" alt="Screenshot 2026-12-22 003311" src="https://github.com/user-attachments/assets/b2ca62c6-bb55-483d-bcdb-4b6dc823a023" />
<img width="1901" height="933" alt="Screenshot 2026-12-22 003325" src="https://github.com/user-attachments/assets/a30dc646-c8b8-4051-a4e1-37c11576fbb8" />



### Processed Video

The application generates an annotated video containing detected objects.



https://github.com/user-attachments/assets/cb385e71-66ca-426a-b11d-077360122f96





## 7. Docker Containerization

Docker is used to package the Flask application and its dependencies into a container image.

This provides a consistent environment for running the application.

### Docker Environment

<img width="1173" height="1022" alt="02-Docker desktop" src="https://github.com/user-attachments/assets/e5cb7233-34d2-49c9-9f60-cd119ba939b9" />


### Docker Image Build

<img width="1032" height="766" alt="03-Docker-build" src="https://github.com/user-attachments/assets/6c40e55c-af32-4fdd-b874-8710262a2d01" />


## 8. Kubernetes Deployment

Kubernetes is used to deploy and manage the containerized AI Video Analytics application.

The project uses the following Kubernetes resources:

- **Deployment:** Manages application Pods and replicas.
- **Service:** Provides network access to application Pods.
- **Horizontal Pod Autoscaler:** Adjusts the number of replicas based on CPU utilization.
- **Persistent Volume Claim:** Provides persistent storage for application data.

### Kubernetes Cluster

<img width="1908" height="771" alt="06_Kubernetes_Cluster_Configuration" src="https://github.com/user-attachments/assets/f38d8bb0-251c-4f5c-933c-28903e771ef3" />


## 9. Horizontal Pod Autoscaling

Horizontal Pod Autoscaler automatically adjusts the number of application Pods based on CPU utilization.

The configured HPA uses a CPU utilization target of 70%, with a minimum of 1 replica and a maximum of 3 replicas.

This helps the application respond to changes in processing workload.

## 10. Persistent Storage

Kubernetes Persistent Volume Claims are used to maintain video and output data beyond the lifecycle of an individual application container.

The application uses persistent storage for:

- Uploaded videos.
- Processed video outputs.

<img width="950" height="322" alt="07_Persistent_Storage_Verification" src="https://github.com/user-attachments/assets/24cc730d-19bf-4ab6-bb82-af984c2cda2f" />


## 11. Development Environment

The project uses Python and PyTorch-based dependencies for AI processing.

<img width="953" height="330" alt="08_PyTorch_Environment_Verification" src="https://github.com/user-attachments/assets/0eea4bb8-c146-4229-abc1-15d54acd128c" />


## 12. Project Structure

```text
AI_Video_Analytics/
│
├── app/
│   ├── __init__.py
│   ├── detector.py
│   ├── video_processor.py
│   └── utils.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   └── pvc.yaml
│
├── screenshots/
│
├── videos/
├── outputs/
│
├── app.py
├── Dockerfile
├── requirements.txt
├── yolov8n.pt
└── README.md
```

### Project Files

<img width="935" height="232" alt="09_Project_File_Location" src="https://github.com/user-attachments/assets/dc5bb9a9-fe60-4a56-93f9-6832968c056d" />


### Application and Docker Configuration

<img width="967" height="888" alt="11_Project_Structure_Docker_Config" src="https://github.com/user-attachments/assets/c2e7a603-53b1-4ba3-b919-3f8a6f219461" />


## 13. Installation and Execution

### Prerequisites

- Python 3.10 or later.
- FFmpeg.
- Docker Desktop.
- Kubernetes and kubectl.
- Kind (Kubernetes in Docker).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Video_Analytics
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

Open the following URL:

```text
http://127.0.0.1:5000
```

### Application Execution

<img width="947" height="562" alt="10_Flask_Application_Execution" src="https://github.com/user-attachments/assets/4bbeb409-daef-4da7-9565-843971afb079" />

## 14. Kubernetes Deployment

The Kubernetes manifests are maintained in the `k8s/` directory.

The application can be deployed using:

```bash
kubectl apply -f k8s/
```

Verify the deployed resources:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get hpa
kubectl get pvc
```

## 15. Project Objectives

- Develop an AI-powered video analytics application.
- Implement real-time frame-by-frame object detection on uploaded videos.
- Generate annotated video outputs.
- Containerize the application using Docker.
- Deploy and manage application workloads using Kubernetes.
- Demonstrate CPU-based automatic scaling.
- Implement persistent storage for video data.

## 16. Conclusion

The AI Video Analytics project combines Artificial Intelligence, video processing, containerization, and Kubernetes orchestration into a single application.

It demonstrates how YOLOv8, OpenCV, and FFmpeg can be integrated with Flask to build a video analytics platform, while Docker and Kubernetes provide deployment, resource management, automatic scaling, and persistent storage capabilities.

## 17. Academic Project

Developed for academic and educational demonstration purposes.

**Project:** AI Video Analytics with Kubernetes Auto-Scaling
