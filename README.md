
# AWS Latency Project

## 📌 Overview
This project benchmarks **inference latency** of a simple ML model deployed on AWS FastAPI servers across multiple regions (e.g., Tokyo, Singapore, Oregon, Frankfurt).

It compares response times to evaluate how **geographic deployment affects performance**.

---

## 📂 Repository Contents
- `latency_test.py` → main script for latency testing  
- `latency_test 2.py` → alternate version of test script  
- `models/simple_model.pkl` → ML model used for inference  
- `latency_test.zip` → (optional) zipped package of test files  

---

## ⚡ How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run latency test:
   ```bash
   python latency_test.py
   ```

---

## 🔒 Security Notes
- **Do NOT upload `.pem` AWS key files** to GitHub.  
- Keep sensitive credentials in `.gitignore`.  

---

## 👨‍💻 Author
- Roy Wu  
  Focus: AI Systems · Latency Benchmarking · Cloud Deployment
