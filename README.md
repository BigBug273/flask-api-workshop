# Flask API Workshop

A simple REST API built with **Python** and **Flask** as part of an API workshop.
This project demonstrates basic API concepts including endpoints, dynamic routes, and deployment.

## 🌐 Live Demo

The API is deployed and publicly accessible on Render:

**Live URL:**
https://flask-api-workshop.onrender.com

Example endpoint:

```
https://flask-api-workshop.onrender.com/hello
```

---

# 📦 Features

This API includes three basic endpoints:

### 1. Home Endpoint

Returns a welcome message.

```
GET /
```

Response:

```
Welcome to your maybe not first API!
```

---

### 2. Hello Endpoint

Returns a JSON greeting.

```
GET /hello
```

Response:

```json
{
  "message": "Hello World!"
}
```

---

### 3. Dynamic User Endpoint

Accepts a parameter from the URL and returns it in JSON.

```
GET /user/<name>
```

Example:

```
/user/John
```

Response:

```json
{
  "username": "John"
}
```

---

# ⚙️ Tech Stack

* Python
* Flask
* Gunicorn
* Render (deployment)

Dependencies are listed in `requirements.txt`.

---

# 🚀 Running the Project Locally

### 1. Clone the repository

```
git clone https://github.com/BigBug273/flask-api-workshop.git
```

```
cd flask-api-workshop
```

---

### 2. Create a virtual environment

```
python -m venv venv
```

Activate it:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Run the API

```
python app.py
```

The server will start at:

```
http://127.0.0.1:5000
```

---

# 🧪 Testing the API

You can test the API using:

* Browser
* Postman
* Curl

Example:

```
http://127.0.0.1:5000/hello
```

or the deployed version:

```
https://flask-api-workshop.onrender.com/hello
```

---

# 📚 Learning Objectives

This project demonstrates:

* What an API is
* How endpoints work
* Handling request/response flow
* Dynamic URL parameters in Flask
* Deploying a Python API to Render

---
