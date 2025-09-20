##  Project Overview

This project benchmarks **inference latency** of a simple machine learning model deployed across multiple AWS regions. A lightweight **scikit-learn logistic regression model** is wrapped in **FastAPI**, deployed on **EC2 instances**, and tested from a local client to measure cross-region latency.

Target use case: real-time systems where **response time is critical** (recommendation engines, fraud detection, IoT, etc.).

---

##  Repository Contents

* **`latency_test.py` / `latency_test 2.py`** → Python scripts to benchmark API latency across AWS regions
* **`models/simple_model.pkl`** → Serialized ML model used for inference
* **`Deploying Machine Learning Models Across AWS Regions to Benchmark Latency.pdf`** → Full project report with implementation details and results
* **`requirements.txt`** → Python dependencies
* **`README.md`** → Project documentation (this file)

---

##  Key Concepts

* **Model**: Logistic Regression on Iris dataset (scikit-learn)
* **Framework**: FastAPI (served with Uvicorn)
* **Infrastructure**: AWS EC2 (Ubuntu, t2.micro)
* **Testing**: Python requests + curl for API latency
* **Deployment Flow**:

  1. Train + pickle model locally (`simple_model.pkl`)
  2. Transfer model to EC2 with `scp`
  3. Build FastAPI app on EC2
  4. Launch server with `uvicorn`
  5. Open AWS Security Groups (HTTP 8000, SSH 22)
  6. Run latency tests from local machine

---

##  Results

Average latency across five trials:

| Region      | Avg Latency (s) |
| ----------- | --------------- |
| Tokyo       | 0.294           |
| Singapore   | 0.423           |
| Oregon      | 0.594           |
| N. Virginia | 0.842           |
| Frankfurt   | 0.934           |

**Insights:**

* Latency increases with geographic distance from client
* Asia-Pacific (Tokyo, Singapore) gave best performance for my location
* Frankfurt was slowest (\~0.93s)

---


## 🛠 Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/roywu0925/AWS-Latency-Project.git
cd AWS-Latency-Project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Latency Test

```bash
python latency_test.py
```

---

##  Key Takeaways

1. **Latency is critical for real-time ML systems**
2. **Deployment details matter** (security groups, background processes)
3. **Geographic region choice directly impacts response time**

---

##  Author

* **Roy Wu**
  Statistics + Computer Science + Math background
  Focus: AI systems, model compression, and cloud deployment
