# Distributed Token Bucket Rate Limiter

A production-grade Rate Limiter implementation using **Python, FastAPI, and Redis**. This project demonstrates how to protect backend APIs from traffic spikes and malicious bursts using the industry-standard Token Bucket algorithm.

## 🏗️ Architecture
* **API Framework:** FastAPI (Python)
* **Data Store:** Redis (Running via Docker)
* **Algorithm:** Token Bucket
* **Concurrency Protection:** Atomic Redis Lua Scripting

## 🚀 Why Lua?
In a highly concurrent, distributed environment, multiple requests from the same user can trigger a race condition, bypassing the rate limit. By pushing the "Read-Calculate-Write" logic directly into a single Lua script, Redis executes the entire operation atomically, guaranteeing 100% mathematical accuracy even during massive traffic spikes.

## 💻 Local Setup (Ubuntu / WSL 2)

### 1. Start the Redis Container
Spin up a lightweight Redis instance on port `6379`:

    docker run -d --name redis-rate-limiter -p 6379:6379 redis:alpine

### 2. Setup the Python Environment
Create an isolated virtual environment and install the dependencies:

    python3 -m venv venv
    source venv/bin/activate
    pip install fastapi uvicorn redis

### 3. Run the Server
Start the FastAPI server with hot-reloading:

    uvicorn main:app --reload

## 🧪 Testing the Rate Limiter
You can test the rate limit enforcement and inspect the HTTP headers (like `X-RateLimit-Remaining`) using `curl`:

    curl -i http://127.0.0.1:8000/api/data

* **Success:** Returns HTTP `200 OK` with the remaining token count.
* **Rate Limited:** Returns HTTP `429 Too Many Requests` once the bucket is empty.