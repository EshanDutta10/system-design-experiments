# Chapter 3: A Framework for System Design Interviews

This chapter outlines the standard 4-step framework for tackling open-ended system design interviews. A 45-minute interview is not about building a perfect system; it is about demonstrating your ability to handle ambiguity, communicate effectively, and make informed trade-offs.

---

## The 4-Step Interview Framework

### Step 1: Understand the Problem and Establish Design Scope (3-10 minutes)
**Never start drawing immediately.** The prompt will intentionally be vague (e.g., "Design a news feed"). Your first job is to ask clarifying questions to box in the scope.
* **Ask about users:** Who is using this? How many Daily Active Users (DAU)?
* **Ask about features:** What are the core features? (e.g., just posting, or also liking/commenting?)
* **Ask about constraints:** Is it read-heavy or write-heavy? Are there geographic constraints?
* **Action Item:** Write down the final agreed-upon scope and assumptions on the whiteboard/document.

### Step 2: Propose High-Level Design and Get Buy-In (10-15 minutes)
Develop a high-level architectural blueprint and ensure the interviewer agrees with your direction before writing any detailed code or diving into specific database schemas.
* **API Endpoints:** Define the core REST/GraphQL endpoints (e.g., `POST /v1/feed`, `GET /v1/feed`).
* **Core Entities:** Sketch out the fundamental database tables (e.g., `User`, `Post`, `Follow`).
* **Block Diagrams:** Draw the client, API Gateway, Web Servers, Database, and Cache. Keep it abstract.
* **Action Item:** Treat the interviewer as a teammate. Say, "Here is my initial high-level approach. Does this align with what you are looking for?"

### Step 3: Design Deep Dive (10-25 minutes)
This is where you prove your engineering depth. The interviewer will usually guide you toward specific components they want you to expand on (e.g., "How do you handle the news feed for a celebrity with 10 million followers?").
* **Scale the Bottlenecks:** Identify single points of failure and explain how to scale them (horizontal scaling, database sharding, replication).
* **Introduce Caching:** Explain where Redis/Memcached fits in to reduce database load.
* **Handle Edge Cases:** Discuss what happens when a node dies, network partitions occur, or traffic spikes unexpectedly.
* **Action Item:** Use the concepts from Chapters 1 and 2 (Load Balancers, Decoupling, Latency math) to justify your decisions.

### Step 4: Wrap Up (3-5 minutes)
The final minutes are for summarizing and showing operational maturity.
* **Identify Flaws:** Be your own harshest critic. Say, "If we had more time, the current bottleneck would be X, and I would solve it by doing Y."
* **Discuss Operations:** Briefly mention how you would monitor the system (metrics, logging, alerting) and handle deployments (CI/CD).
* **Action Item:** Recap the journey from the vague prompt to the final architecture.

---

## 🚦 System Design Do's and Don'ts

### ✅ DO:
* Think out loud. Your thought process is more important than the final answer.
* Ask clarifying questions.
* Mention alternative approaches and explicitly state the trade-offs of the one you chose.
* Round your numbers during back-of-the-envelope estimation.

### ❌ DON'T:
* Don't jump straight into the solution without defining the scope.
* Don't silently stare at the whiteboard for 5 minutes.
* Don't get defensive if the interviewer challenges your design.
* Don't over-engineer early. Start simple, then scale.