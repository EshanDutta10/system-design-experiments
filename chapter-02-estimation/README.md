# Chapter 2: Back-of-the-Envelope Estimation

This chapter focuses on the mental math required to evaluate system performance, capacity requirements, and architectural trade-offs during a system design interview.

---

## 1. Latency Numbers Every Programmer Should Know

Understanding the orders of magnitude difference between various operations is critical for identifying system bottlenecks.

![Latency Numbers Every Programmer Should Know](./info.png)

### Key Architectural Takeaways:
* **Memory vs. Disk:** Main memory (RAM) is orders of magnitude faster than disk. Caching is almost always required for high-performance, read-heavy systems.
* **Disk Seeks are Expensive:** Avoid random disk seeks whenever possible. Sequential reads/writes (even on slower mechanical disks) are significantly faster than random access.
* **Compression is Cheap:** CPU cycles are generally cheaper and faster than network bandwidth. Simple compression algorithms are fast—always compress data before sending it over the internet if possible.
* **Network Latency is Physical:** Data centers are physically separated. Sending packets across regions (e.g., California to the Netherlands) introduces unavoidable physical latency. Design systems to minimize cross-region chatter.

---

## 2. High Availability & SLAs

High Availability (HA) measures a system's ability to remain continuously operational. It is measured as a percentage, aiming as close to 100% (zero downtime) as possible.

* **SLA (Service Level Agreement):** A formal agreement between a service provider and a customer defining the expected level of uptime.
* **The Industry Standard:** Major cloud providers (Amazon, Google, Microsoft) typically set their baseline SLAs at **99.9%** or higher.

### The "Nines" of Uptime
Availability is traditionally measured in "nines." Knowing roughly how much downtime a specific "nine" translates to per year is an excellent cheat code for interviews:

| Availability % | Label | Estimated Downtime per Year | Estimated Downtime per Day |
| :--- | :--- | :--- | :--- |
| **99%** | Two Nines | ~ 3.65 days | ~ 14.4 minutes |
| **99.9%** | Three Nines | ~ 8.77 hours | ~ 1.44 minutes |
| **99.99%** | Four Nines | ~ 52.6 minutes | ~ 8.64 seconds |
| **99.999%** | Five Nines | ~ 5.26 minutes | ~ 0.86 seconds |
| **99.9999%** | Six Nines | ~ 31.5 seconds | ~ 0.08 seconds |