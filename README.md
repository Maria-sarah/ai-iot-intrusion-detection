# AI-Based IoT Intrusion Detection System

An AI-powered Intrusion Detection System (IDS) for Internet of Things (IoT) networks that detects malicious network activities using Machine Learning and provides a real-time web dashboard for monitoring security events.

---

## Features

- User Authentication
- Real-time Intrusion Monitoring
- Machine Learning-based Intrusion Detection
- Dashboard Analytics
- Intrusion Log Management
- Attack Category Management
- Interactive Data Visualization
- MySQL Database Integration

---

## Technologies Used

### Programming Language
- Python

### Backend
- Flask
- Flask-Login
- Flask-SocketIO
- SQLAlchemy

### Machine Learning
- Scikit-learn
- Random Forest
- Pandas
- NumPy

### Database
- MySQL

### Frontend
- HTML
- CSS
- Bootstrap
- JavaScript
- Chart.js

---

## Project Structure

```
ai_iot_intrusion_detection/
│
├── ai_attack_sim/
│   └── attack_sim.py
│
├── ids_web_app/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── requirements.txt
│   ├── services/
│   ├── static/
│   └── templates/
│
├── realtime_ids_backend/
│
├── screenshots/
│   ├── dashboard.jpeg
│   └── intrusion_logs.jpeg
│
└── README.md
```

---

## Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.jpeg)

### Intrusion Logs

![Intrusion Logs](screenshots/intrusion_logs.jpeg)

---

## Installation

### Clone the repository

```bash
git clone https://github.com/Maria-sarah/ai-iot-intrusion-detection.git
```

### Navigate to the Flask application

```bash
cd "ai_iot_intrusion_detection/ids_web_app"
```

### Create a virtual environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure the database

Update the database configuration inside `config.py` with your MySQL credentials.

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Machine Learning Workflow

1. Collect IoT network traffic
2. Perform data preprocessing and feature engineering
3. Train the Random Forest classifier
4. Predict intrusion categories
5. Store results in the database
6. Visualize intrusion analytics through the dashboard

---

## Future Enhancements

- Deep Learning-based intrusion detection
- Real-time packet capture
- Cloud deployment
- Explainable AI (XAI)
- Automated threat response

---

## Author

**Maria Sarah Robin**

GitHub: https://github.com/Maria-sarah
