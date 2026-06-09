# System Design Experiments

This repository contains practical, containerized implementations of core system design concepts, demonstrating how systems scale from a single user to millions of concurrent requests.

---

## Repository Structure

The experiments are organized chronologically, following an evolutionary architecture path.

* **[Chapter 1: Scaling From Zero to Millions](./chapter-01-scaling/README.md)**: Explore how a simple single-server setup evolves to include database separation, retry logic, horizontal scaling, and load balancing.

* **[Chapter 2: Back-of-the-envelope Estimation](./chapter-02-estimation/README.md)**: A cheat sheet for latency numbers and high availability SLAs.

* **[Chapter 3: Interview Framework](./chapter-03-framework/README.md)**: The 4-step playbook for structuring a 45-minute system design interview.

---

### Prerequisites

You will need the following tools installed:
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) or Docker Engine with Docker Compose.
* [curl](https://curl.se/) or a similar API testing tool.