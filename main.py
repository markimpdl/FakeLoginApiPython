from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# This is the "fake database"
FAKE_USER = {
    "email": "student@test.com",
    "password": "1234",
    "name": "Student"
}

class LoginRequest(BaseModel):
    email: str
    password: str

@app.post("/api/login")
def login(req: LoginRequest):
    # Fake validation rule
    if req.email == FAKE_USER["email"] and req.password == FAKE_USER["password"]:
        return {
            "message": "Login successful",
            "token": "fake-token-123",
            "user": { "name": FAKE_USER["name"], "email": FAKE_USER["email"] }
        }

    # If wrong, return HTTP 401
    raise HTTPException(status_code=401, detail="Invalid email or password")
