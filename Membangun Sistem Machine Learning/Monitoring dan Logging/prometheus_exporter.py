from flask import Flask, request, jsonify, Response
import requests
import time
import psutil
from prometheus_client import Counter, Histogram, Gauge, Summary, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# METRIK INFRASTRUKTUR & API
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'http_status'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP Request Latency')
CPU_USAGE = Gauge('system_cpu_usage', 'CPU Usage Percentage')
RAM_USAGE = Gauge('system_ram_usage', 'RAM Usage Percentage')
ERROR_COUNT = Counter('model_inference_errors_total', 'Total Model Inference Errors')

# METRIK INPUT DATA / FEATURES 
# Menggunakan Gauge untuk memantau nilai rata-rata input yang masuk
DISCOUNT_VALUE = Gauge('input_discount_amount', 'Value of Discount Amount')
SESSION_DURATION = Gauge('input_session_duration', 'Value of Session Duration Minutes')
PAGES_VIEWED = Gauge('input_pages_viewed', 'Number of Pages Viewed')
CUSTOMER_RATING = Gauge('input_customer_rating', 'Value of Customer Rating')

# METRIK PERFORMANCE
# Summary memberikan gambaran observasi seperti rata-rata dan count
PREDICTION_SUMMARY = Summary('model_prediction_latency_summary', 'Summary of prediction time')

@app.route('/metrics', methods=['GET'])
def metrics():
    CPU_USAGE.set(psutil.cpu_percent())
    RAM_USAGE.set(psutil.virtual_memory().percent)
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

@app.route('/predict', methods=['POST'])
def predict():
    start_time = time.time()
    data = request.get_json()
    
    # Ekstraksi data untuk monitoring fitur
    try:
        input_vals = data['dataframe_split']['data'][0]
        DISCOUNT_VALUE.set(input_vals[0])
        SESSION_DURATION.set(input_vals[1])
        PAGES_VIEWED.set(input_vals[2])
        CUSTOMER_RATING.set(input_vals[4])
    except (KeyError, IndexError):
        pass 

    api_url = "http://127.0.0.1:5050/invocations"
    
    try:
        response = requests.post(api_url, json=data)
        status_code = response.status_code
        
        # Record Latency & Count
        duration = time.time() - start_time
        REQUEST_LATENCY.observe(duration)
        PREDICTION_SUMMARY.observe(duration)
        REQUEST_COUNT.labels(method='POST', endpoint='/predict', http_status=status_code).inc()
        
        return jsonify(response.json()), status_code
    
    except Exception as e:
        ERROR_COUNT.inc()
        REQUEST_COUNT.labels(method='POST', endpoint='/predict', http_status=500).inc()
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)