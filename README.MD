# Fake Login API – Python FastAPI (Beginner Friendly)

This project is a **very simple Fake Login API** built with **Python + FastAPI**, designed for beginners and for use with frontend apps (such as a .NET MAUI app).

The API exposes a single endpoint to simulate a login process.

---

## Requirements

- Python 3.9 or higher
- Basic terminal usage (CMD, PowerShell, or Terminal)

---

## B2) Create and activate a virtual environment

Using a virtual environment keeps dependencies isolated and avoids conflicts.

### Create the virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

After activation, you should see `(venv)` in your terminal.

---

## B3) Install FastAPI and Uvicorn

FastAPI is the framework used to build the API.  
Uvicorn is the server that runs the API.

```bash
pip install fastapi uvicorn
```

To confirm installation:

```bash
pip list
```

You should see `fastapi` and `uvicorn` in the list.

---

## B5) Run the API

Make sure you are in the project folder and the virtual environment is active.

Run the server with:

```bash
uvicorn main:app --host 0.0.0.0 --port 3000
```

If everything is correct, you will see output similar to:

```text
Uvicorn running on http://0.0.0.0:3000
```

The API is now running.

---

## B6) Test the API using Swagger UI

FastAPI automatically generates interactive documentation.

### Open in your browser:

```text
http://localhost:3000/docs
```

You will see the **Swagger UI**.

---

### Test the Login Endpoint

1. Open **POST /api/login**
2. Click **Try it out**
3. Use the following JSON:

#### Correct login
```json
{
  "email": "student@test.com",
  "password": "1234"
}
```

**Expected response:**
- HTTP 200
- Login success message
- Fake token

---

#### Wrong login
```json
{
  "email": "test@test.com",
  "password": "0000"
}
```

**Expected response:**
- HTTP 401
- Invalid email or password

---

## Notes for Mobile Apps (Important)

If this API is used by an **Android Emulator**:

- `localhost` ❌ will NOT work
- Use:
```text
http://10.0.2.2:3000
```

Example endpoint:
```text
http://10.0.2.2:3000/api/login
```

---

## End

This Fake API is intentionally simple and perfect for:
- Learning login flows
- Connecting with frontend apps
- Teaching API basics without complexity
