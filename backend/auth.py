from fastapi import APIRouter, HTTPException
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter()
SECRET = "your-secret-key"
ALGORITHM = "HS256"

@router.post("/login")
def login(body: dict):
    if body.get("username") == "admin" and body.get("password") == "admin":
        token = jwt.encode(
            {"sub": "admin", "exp": datetime.utcnow() + timedelta(hours=8)},
            SECRET, algorithm=ALGORITHM
        )
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")