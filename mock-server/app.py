from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

# Global variable ko hata dein (Line 6-7 delete karein)

@app.route('/api/health')
def health():
    return {"status": "ok"}

@app.route('/api/customers')
def get_customers():
    # --- HAR REQUEST PAR FRESH READ ---
    try:
        with open('data/customers.json', 'r') as f:
            all_customers = json.load(f)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    # ----------------------------------

    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))

    start = (page - 1) * limit
    end = start + limit

    return jsonify({
        "data": all_customers[start:end], # all_customers use karein
        "total": len(all_customers),
        "page": page,
        "limit": limit
    })

@app.route('/api/customers/<customer_id>')
def get_customer(customer_id):
    # Yahan bhi fresh data read karna hoga agar bina restart ke update chahiye
    with open('data/customers.json', 'r') as f:
        all_customers = json.load(f)
        
    for c in all_customers:
        if str(c['customer_id']) == str(customer_id): # String comparison safe rehta hai
            return jsonify(c)
    return {"error": "Not found"}, 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)