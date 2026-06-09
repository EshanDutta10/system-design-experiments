# Chapter 1: Scaling From Zero to Millions

This chapter demonstrates the incremental evolution of a web application architecture to handle massive traffic, eliminate single points of failure, and decouple services.

---

### Stage 1: The Single Server Setup
**Directory:** `./stage-1-single-server`

The simplest possible architecture. The Web Tier (Express.js) and the Data Tier (SQLite in-memory) run on the exact same machine (a single Docker container).

* **How it works:** Traffic hits the server directly. The server processes the logic and writes to the local disk/RAM.
* **The Problem:** Single point of failure. If the server crashes, the database goes down with it. If traffic spikes, the CPU is maxed out, and the application dies. If the container restarts, all data is permanently lost.

### Stage 2: Database Separation (Decoupling)
**Directory:** `./stage-2-database-split`

The Web Tier and Data Tier are separated into distinct, isolated environments using Docker Compose.

* **How it works:** The Node.js API runs in one container, while an enterprise-grade PostgreSQL database runs in another. They communicate over a private virtual network. Application-level retry logic ensures the web server can recover if the database boots slowly or drops the connection.
* **The Problem:** While the database is now safe and persistent, there is still only *one* web server. A massive spike in traffic (e.g., 100,000 concurrent users) will still overwhelm the single Node.js container, causing the API to go offline.

### Stage 3: Horizontal Scaling & Load Balancing
**Directory:** `./stage-3-load-balancer`

The architecture introduces horizontal scaling (adding more servers instead of bigger servers) to handle massive concurrent traffic.

* **How it works:** Three identical Node.js web containers are deployed. An Nginx Load Balancer is placed in front of them. The web containers are completely hidden from the public internet (no exposed ports). Nginx catches all incoming traffic on port 80 and uses a Round-Robin algorithm to distribute the requests evenly across the private IP addresses of the three web nodes.
* **The Benefit:** If one web node crashes, Nginx seamlessly routes traffic to the surviving two. The system is highly available, fault-tolerant, and ready for massive traffic.

---

### Tech Stack Used
* **Routing / Gateway:** Nginx
* **Web Tier:** Node.js, Express.js
* **Data Tier:** PostgreSQL, SQLite
* **Infrastructure:** Docker, Docker Compose