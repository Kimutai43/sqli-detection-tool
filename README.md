# 🔐 SQL Injection Detection Tool

A full-stack web security tool designed to detect SQL Injection vulnerabilities in web applications using automated scanning, AI-based anomaly detection, and real-time visualization.

---

## 🚀 Features

* 🔍 **SQL Injection Detection**

  * Error-based detection
  * Time-based detection
  * Payload injection testing

* 🤖 **AI-Based Anomaly Detection**

  * Detects unusual response patterns
  * Identifies hidden vulnerabilities

* 🌐 **Multi-Page Crawling**

  * Scans multiple endpoints automatically

* 🔐 **Authentication System**

  * JWT-based login
  * Protected API endpoints

* 📊 **Interactive Dashboard**

  * Severity filtering (High / Medium / Low)
  * Risk scoring (0–10)
  * Chart visualization (Chart.js)

* 📄 **PDF Report Generation**

  * Download scan results
  * Includes vulnerabilities + risk score

* ⚡ **Multi-threaded Scanning**

  * Faster performance using parallel requests

---

## 🧱 Tech Stack

### Backend

* Python
* FastAPI
* Requests
* BeautifulSoup
* ReportLab
* python-jose (JWT Auth)

### Frontend

* HTML, CSS, JavaScript
* Chart.js

---

## 📁 Project Structure

```
backend/
 ├── main.py
 ├── scanner.py
 ├── crawler.py
 ├── payloads.py
 ├── ai_detector.py
 ├── bruteforce.py
 ├── session_tester.py
 ├── waf_detector.py
 ├── report.py
 └── requirements.txt

frontend/
 └── index.html
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/sqli-detection-tool.git
cd sqli-detection-tool
```

---

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create `.env` file:

```env
SECRET_KEY=your_secret_key
```

Run server:

```bash
uvicorn main:app --reload
```

---

### 3. Frontend Setup

Open `index.html` in your browser
OR deploy using Netlify

---

## 🔐 API Endpoints

### Login

```
POST /login
```

### Scan Website

```
POST /scan
```

### Generate Report

```
POST /scan-report
```

---

## 📊 Example Response

```json
{
  "status": "success",
  "data": {
    "sqli": [...],
    "session": {...},
    "waf": true,
    "bruteforce": {...},
    "risk_score": 7
  }
}
```

---

## 🚀 Deployment

### Backend (Render)

* Build: `pip install -r requirements.txt`
* Start: `uvicorn main:app --host 0.0.0.0 --port 10000`

### Frontend (Netlify)

* Upload `index.html`
* Update API URLs to deployed backend

---

## ⚠️ Disclaimer

This tool is intended for **educational and authorized security testing only**.
Do not use it on systems without permission.

---

## 💼 Use Case

* Security testing
* Bug bounty automation
* Learning web security
* Portfolio project

---

## 🧠 Future Improvements

* Database integration (store scans)
* User account system
* Advanced ML model for detection
* CI/CD security integration

---

## 👨‍💻 Author

**Brian Kimutai**

---

## ⭐ Support

If you found this project useful, give it a ⭐ on GitHub!
