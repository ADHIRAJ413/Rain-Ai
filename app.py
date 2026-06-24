import os
from flask import Flask, render_template, request, jsonify
from rag.query import get_rag_response
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Shared rainfall data source (from main.py)
CITY_MONTHLY_AVG = {
    "Ahmedabad": [2, 1, 1, 2, 7, 100, 290, 250, 150, 30, 5, 2],
    "Bengaluru": [3, 6, 15, 45, 110, 105, 115, 170, 215, 170, 60, 15],
    "Chennai": [25, 5, 5, 15, 40, 60, 100, 150, 140, 280, 400, 190],
    "Delhi": [18, 22, 15, 12, 15, 75, 210, 230, 125, 20, 5, 10],
    "Hyderabad": [5, 10, 15, 25, 30, 110, 180, 160, 170, 100, 25, 5],
    "Mumbai": [1, 1, 1, 1, 15, 520, 800, 550, 320, 90, 10, 2],
    "Pune": [1, 1, 2, 8, 30, 150, 200, 140, 150, 80, 20, 5],
}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# --- Routes for Pages ---

@app.route('/')
def home():
    """Home Page with Calculator"""
    return render_template('index.html')

@app.route('/chat')
def chat():
    """AI Advisor Chat Page"""
    return render_template('chat.html')

@app.route('/impact')
def impact():
    """Social Impact Page"""
    return render_template('impact.html')

# --- API Endpoints ---

@app.route('/api/calculate', methods=['POST'])
def calculate():
    """Handle harvesting calculations"""
    data = request.json
    city = data.get('city', '')
    area = float(data.get('area', 0))
    surface = data.get('surface', 'rooftop')
    
    efficiency = 0.8
    coefficients = {"rooftop": 0.85, "paved": 0.6, "garden": 0.2}
    coeff = coefficients.get(surface, 0.8)
    overall_efficiency = efficiency * coeff
    
    monthly = CITY_MONTHLY_AVG.get(city)
    if monthly:
        total_annual_rainfall = sum(monthly)
        avg_rainfall = total_annual_rainfall / 12
    else:
        avg_rainfall = 83.3
    
    area_m2 = area * 0.0929
    litres = avg_rainfall * area_m2 * overall_efficiency
    annual_litres = litres * 12
    monthly_avg = litres
    
    return jsonify({
        "potential": f"{monthly_avg:,.0f}",
        "annual_potential": f"{annual_litres:,.0f} Litres",
        "monthly_potential": f"{monthly_avg:,.0f} Litres",
        "rainfall_mm": f"{avg_rainfall:.0f}",
        "impact": "Significant",
        "recommendation": f"Install a {annual_litres/10:.0f}L storage tank."
    })

@app.route('/api/ask', methods=['POST'])
def ask():
    """Handle RAG AI queries"""
    data = request.json
    question = data.get('question')
    if not question:
        return jsonify({"error": "No question provided"}), 400
    
    result = get_rag_response(question)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
