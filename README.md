# 🚀 Kafka + Spark Real-Time Streaming Pipeline

## 📌 Overview
This project implements a real-time data streaming pipeline using **Apache Kafka**, **Apache Spark Streaming**, and **Docker Compose**.

It simulates live data ingestion, processes streaming data in real time, and demonstrates a distributed big data architecture similar to production systems.

---

## 🧠 Architecture

The pipeline consists of the following components:

- **Kafka Producer** → Generates real-time streaming data
- **Kafka Broker** → Handles message streaming between services
- **Spark Streaming** → Processes and transforms data in real time
- **Docker Compose** → Orchestrates the full distributed environment

---

## ⚙️ Tech Stack

- Apache Kafka  
- Apache Spark Streaming  
- Python  
- Docker & Docker Compose  
- Big Data Distributed Systems Concepts  

---

## 📂 Project Structure

```

producer.py              # Kafka producer (data generator)
spark_streaming.py       # Spark streaming consumer & processor
clean.py                 # Data preprocessing utilities
docker-compose.yml       # Multi-container setup
data/                    # Sample datasets (if any)
screenshots/            # System outputs & UI screenshots
config/                 # Configuration files

````

---

## 🔄 How It Works

1. Kafka Producer generates continuous streaming data
2. Data is sent to Kafka topics in real time
3. Spark Streaming consumes the data
4. Data is cleaned and processed on the fly
5. Output is displayed or stored for further analysis

---

## 🐳 How to Run the Project

### 1️⃣ Start Docker containers
```bash
docker-compose up -d
````

### 2️⃣ Run Kafka Producer

```bash
python producer.py
```

### 3️⃣ Run Spark Streaming Job

```bash
python spark_streaming.py
```

---

## 📊 Features

* Real-time streaming data processing
* Distributed system architecture
* Scalable and modular design
* Containerized environment using Docker
* Kafka-based messaging system
* Spark-based stream processing

---

## 📸 Screenshots

Add screenshots of:

* Kafka containers running
* Spark streaming output logs
* Docker dashboard (`docker ps`)
* Data flow results

---

## 🎯 Key Learning Outcomes

* Building real-time data pipelines
* Working with Apache Kafka messaging system
* Stream processing using Spark Streaming
* Designing distributed architectures
* Docker-based system orchestration

---

## 👩‍💻 Author

**Data Engineering & Machine Learning Enthusiast**
