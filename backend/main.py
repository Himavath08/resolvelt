from fastapi import FastAPI
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials, firestore
import os

# Load environment variables
load_dotenv()

# Connect to Firebase
cred = credentials.Certificate(os.getenv("FIREBASE_KEY_PATH"))
firebase_admin.initialize_app(cred)
db = firestore.client()

# Create FastAPI app
app = FastAPI(title="ResolveIt API", version="1.0")

# Test route
@app.get("/")
def home():
    return {"message": "ResolveIt backend is running ✅"}

# Test Firestore connection
@app.get("/test-db")
def test_db():
    db.collection("test").document("ping").set({"status": "connected"})
    return {"message": "Firestore connected ✅"}