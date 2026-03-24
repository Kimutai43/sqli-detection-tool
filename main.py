from time import time
last_request = {}
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from scanner import full_scan
from report import generate_report
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from jose import jwt, JWTError
import logging

# 🔥 Logging setup
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="SQL Injection Detection API")

# 🔐 SECRET KEY (change in production)
SECRET = "supersecretkey"

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Request model
class ScanRequest(BaseModel):
    url: str


# 🔐 AUTH SYSTEM
from fastapi.security import OAuth2PasswordBearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


@app.post("/login")
def login():
    token = jwt.encode({"user": "admin"}, SECRET, algorithm="HS256")
    return {"access_token": token}


# 🔍 FULL SCAN
@app.post("/scan")
def scan(request: ScanRequest, user=Depends(verify_token)):
    try:
        # ✅ 1. INPUT VALIDATION
        if not request.url.startswith("http"):
            raise HTTPException(status_code=400, detail="Invalid URL")

        # ✅ 2. RATE LIMIT
        from time import time
        global last_request

        user_ip = "local"  # simple version

        if user_ip in last_request and time() - last_request[user_ip] < 2:
            raise HTTPException(status_code=429, detail="Too many requests")

        last_request[user_ip] = time()

        # ✅ 3. LOGGING
        logging.info(f"Scanning URL: {request.url}")

        # ✅ 4. RUN SCAN
        results = full_scan(request.url)

        return {"status": "success", "data": results}

    except HTTPException:
        raise  # keep original error

    except Exception as e:
        logging.error(f"Scan error: {str(e)}")
        raise HTTPException(status_code=500, detail="Scan failed")

# 📄 REPORT DOWNLOAD
@app.post("/scan-report")
def scan_report(request: ScanRequest, user=Depends(verify_token)):
    try:
        logging.info(f"Generating report for: {request.url}")
        results = full_scan(request.url)

        filename = "report.pdf"
        generate_report(results, filename)

        return FileResponse(
            path=filename,
            media_type="application/pdf",
            filename=filename
        )
    except Exception as e:
        logging.error(f"Report error: {str(e)}")
        raise HTTPException(status_code=500, detail="Report generation failed")


# 🧪 HEALTH CHECK
@app.get("/")
def home():
    return {"message": "API is running"}