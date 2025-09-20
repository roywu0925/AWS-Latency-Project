import requests
import time


endpoints = {
    "Tokyo": "http://18.182.43.252:8000/predict",
    "Singapore": "http://18.140.59.113:8000/predict",
    "Oregon": "http://54.188.168.62:8000/predict",
    "N. Virginia": "http://44.204.145.225:8000/predict",
    "Frankfurt": "http://3.75.210.73:8000/predict",
}


payload = {"features": [5.1, 3.5, 1.4, 0.2]} 
num_trials = 5

summary = {}

for region, url in endpoints.items():
    latencies = []
    print(f"\n📡 Testing {region}...")
    for i in range(num_trials):
        try:
            start = time.time()
            response = requests.post(url, json=payload, timeout=10)
            elapsed = time.time() - start
            latencies.append(elapsed)
            print(f"  Trial {i+1}: {elapsed:.3f} sec  | Status {response.status_code}")
        except Exception as e:
            print(f"  Trial {i+1}: ❌ Failed - {e}")
            latencies.append(None)

    valid_latencies = [l for l in latencies if l is not None]
    if valid_latencies:
        avg = sum(valid_latencies) / len(valid_latencies)
        summary[region] = avg
        print(f"Average latency to {region}: {avg:.3f} sec")
    else:
        summary[region] = None
        print(f"❌ All requests to {region} failed.")


print("\n======================")
print("🌍 Latency Summary:")
for region, avg in sorted(summary.items(), key=lambda x: x[1] or 999):
    if avg:
        print(f"{region:12s} : {avg:.3f} sec")
    else:
        print(f"{region:12s} : ❌ Failed")
