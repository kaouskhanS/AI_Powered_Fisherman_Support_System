# 🎣 AI Powered Fisherman Support System

An AI-powered web application that helps fishermen identify the best fishing locations by combining weather data, machine learning predictions, and interactive map visualization. The system provides real-time weather alerts, recommends suitable fishing spots, and assists in making safer and more productive fishing decisions.

---

## 📖 Project Overview

The **AI Powered Fisherman Support System** is designed to improve fishing efficiency and safety by leveraging Artificial Intelligence and real-time weather information. The application predicts suitable fishing spots using machine learning while providing weather alerts through an interactive web interface.

---

## 🚀 Features

- 🌊 AI-based fishing spot recommendation
- ☁️ Real-time weather monitoring
- ⚠️ Weather alert notifications
- 🗺️ Interactive map visualization
- 🤖 Machine Learning prediction model
- 📊 Data preprocessing and model training
- 🐳 Docker support for easy deployment
- 💻 Responsive React frontend
- ⚡ FastAPI backend

---

## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- JavaScript

### Backend
- FastAPI
- Python
- REST API

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

### APIs
- OpenWeather API

### Deployment
- Docker
- Docker Compose

---

## 📂 Project Structure

```
AI_Powered_Fisherman_Support_System/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── data/
│   │   ├── ml/
│   │   ├── models/
│   │   ├── services/
│   │   ├── core.py
│   │   └── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/AI_Powered_Fisherman_Support_System.git
```

```bash
cd AI_Powered_Fisherman_Support_System
```

---

## 🔑 Configure Environment Variables

Create a `.env` file inside the **backend** folder.

```env
OPENWEATHER_API_KEY=your_api_key_here
```

---

## ▶️ Run Using Docker

```bash
docker-compose up --build
```

---

## 🌐 Application URLs

| Service | URL |
|----------|-----------------------|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000/api |

---

## 🤖 Train the Machine Learning Model

Open the backend container.

```bash
docker exec -it <backend_container> bash
```

Run preprocessing.

```bash
python app/ml/preprocess.py
```

Train the model.

```bash
python app/ml/train.py
```

---

## 📊 Machine Learning Workflow

1. Collect fishing location dataset
2. Data preprocessing
3. Feature engineering
4. Train ML model
5. Predict suitable fishing spots
6. Display recommendations on map

---

## 📌 Core Modules

- AI Fishing Spot Recommendation
- Weather Monitoring
- Weather Alert System
- Interactive Map View
- REST API Services
- Machine Learning Model
- Data Processing Pipeline

---

## 📷 Screenshots

Add screenshots of:

- Home Page
- Weather Alert
- Fishing Spot Recommendation
- Interactive Map
- Prediction Results

Store them inside a `screenshots/` folder.

---

## 📈 Future Enhancements

- GPS integration
- Live satellite data
- Mobile application
- Fish species prediction
- Ocean current analysis
- Multi-language support
- User authentication
- Historical fishing analytics

---

## 📦 Requirements

### Backend

- Python 3.10+
- FastAPI
- Pandas
- NumPy
- Scikit-learn
- Requests

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 🎯 Project Objectives

- Improve fishermen's safety.
- Recommend suitable fishing locations.
- Provide real-time weather information.
- Reduce unnecessary fuel consumption.
- Improve fishing productivity using AI.

---

## 👨‍💻 Author

* Kous khan S and Sujitha A**

- Aspiring Data Analyst
- Machine Learning Enthusiast
- Python Developer
- Full Stack Developer

---

## 📄 License

This project is developed for educational and research purposes. Feel free to use and enhance it for learning.

1. Create a `.env` file inside `backend/` with:
   OPENWEATHER_API_KEY=your_api_key_here

2. Build and run:
   docker-compose up --build

3. Backend API: http://localhost:8000/api
   Frontend: http://localhost:3000

4. Train model (optional):
   docker exec -it <backend_container> bash
   python app/ml/preprocess.py
   python app/ml/train.py
