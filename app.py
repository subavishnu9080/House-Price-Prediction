from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3, joblib, pandas as pd
import os
import sys

# Add the current directory to sys.path to ensure imports work correctly
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from data.routes.buy import buy_bp
from data.routes.rent import rent_bp
from data.routes.sell import sell_bp
from data.routes.hp_advice import hp_advice_bp
from data.routes.help import help_bp
from data.routes.home_loans import home_loans_bp
from data.routes.recommendations import recommendations_bp

app = Flask(__name__)

app.register_blueprint(buy_bp, url_prefix='/buy')
app.register_blueprint(rent_bp, url_prefix='/rent')
app.register_blueprint(sell_bp, url_prefix='/sell')
app.register_blueprint(hp_advice_bp, url_prefix='/hp-advice')
app.register_blueprint(help_bp, url_prefix='/help')
app.register_blueprint(home_loans_bp, url_prefix='/home-loans')
app.register_blueprint(recommendations_bp, url_prefix='/recommendations')

app.secret_key = 'your_secret_key_here'  # Set the secret key for sessions

# Load trained model if available
try:
    model = joblib.load('models/price_model.joblib')
except:
    model = None

@app.route('/')
def index():
    # Define Coimbatore locations and budgets for frontend use
    coimbatore_locations = [
        "Gandhipuram", "RS Puram", "Saibaba Colony", "Peelamedu", "Singanallur",
        "Ganapathy", "Ramanathapuram", "Town Hall", "Ukkadam", "Podanur",
        "Kuniyamuthur", "Sundarapuram", "Madukkarai", "Sulur", "Annur",
        "Pollachi", "Valparai", "Mettupalayam", "Karamadai", "Periyanaickenpalayam"
    ]
    budgets = [
        {"min": 0, "max": 1000000, "label": "Below 10 Lakh"},
        {"min": 1000000, "max": 3000000, "label": "10 Lakh - 30 Lakh"},
        {"min": 3000000, "max": 5000000, "label": "30 Lakh - 50 Lakh"},
        {"min": 5000000, "max": 10000000, "label": "50 Lakh - 1 Crore"},
        {"min": 10000000, "max": 0, "label": "Above 1 Crore"}
    ]

    # Mock data for boxes
    boxes = {
        "owner_properties": {
            "count": 4047,
            "description": "Direct from owners",
            "image_url": "/static/owner_properties.jpg"
        },
        "projects": {
            "count": 49,
            "description": "New developments",
            "image_url": "/static/projects.jpg"
        },
        "budget_homes": {
            "count": 435,
            "description": "Affordable options",
            "image_url": "/static/budget_homes.jpg"
        },
        "premium_properties": {
            "count": 123,
            "description": "Luxury listings",
            "image_url": "/static/premium_properties.jpg"
        }
    }

    return render_template('index.html', locations=coimbatore_locations, budgets=budgets, boxes=boxes)

def calculate_realistic_price(location, property_type, min_budget, max_budget):
    """
    Calculate realistic property prices for Coimbatore based on location and property type
    """
    # Base price per square foot for different locations in Coimbatore
    location_base_prices = {
        "Gandhipuram": 4500, "RS Puram": 5500, "Saibaba Colony": 5000, "Peelamedu": 4800,
        "Singanallur": 4200, "Ganapathy": 4000, "Ramanathapuram": 4600, "Town Hall": 5200,
        "Ukkadam": 3800, "Podanur": 3500, "Kuniyamuthur": 3600, "Sundarapuram": 3700,
        "Madukkarai": 3400, "Sulur": 3300, "Annur": 3200, "Pollachi": 3100, "Valparai": 2800,
        "Mettupalayam": 3000, "Karamadai": 2900, "Periyanaickenpalayam": 3100
    }

    # Property type multipliers
    property_multipliers = {
        "flat": 1.0, "apartment": 1.1, "house": 1.2, "villa": 1.5,
        "plot": 0.8, "commercial": 1.3, "office": 1.4
    }

    # Get base price for location (default to average if location not found)
    base_price = location_base_prices.get(location, 4000)  # Default to ₹4000/sq.ft

    # Get property multiplier (default to 1.0 if type not found)
    prop_multiplier = property_multipliers.get(property_type.lower(), 1.0)

    # Calculate base price per square foot
    price_per_sqft = base_price * prop_multiplier

    # Add some randomization for realistic variation (±15%)
    import random
    variation = random.uniform(0.85, 1.15)
    price_per_sqft = price_per_sqft * variation

    # Estimate property size based on budget range
    if max_budget > 0:
        # Estimate size based on budget (assuming reasonable size ranges)
        if max_budget <= 1000000:  # Below 10 Lakh
            estimated_size = random.uniform(400, 600)  # 400-600 sq.ft
        elif max_budget <= 3000000:  # 10-30 Lakh
            estimated_size = random.uniform(600, 1000)  # 600-1000 sq.ft
        elif max_budget <= 5000000:  # 30-50 Lakh
            estimated_size = random.uniform(1000, 1500)  # 1000-1500 sq.ft
        elif max_budget <= 10000000:  # 50 Lakh - 1 Crore
            estimated_size = random.uniform(1500, 2500)  # 1500-2500 sq.ft
        else:  # Above 1 Crore
            estimated_size = random.uniform(2500, 4000)  # 2500-4000 sq.ft
    else:
        # Default size if no budget specified
        estimated_size = random.uniform(800, 1200)  # 800-1200 sq.ft

    # Calculate total price
    total_price = price_per_sqft * estimated_size

    # Ensure price is within budget range if specified
    if min_budget > 0 and total_price < min_budget:
        total_price = min_budget * random.uniform(1.0, 1.1)
    if max_budget > 0 and total_price > max_budget:
        total_price = max_budget * random.uniform(0.9, 1.0)

    # Round to nearest 1000 for realistic pricing
    total_price = round(total_price / 1000) * 1000

    return int(total_price)

@app.route('/api/predict', methods=['GET','POST'])
def predict():
    data = request.json or request.args

    # Extract features from request data
    location = data.get('location', '')
    property_type = data.get('property_type', '')
    min_budget = data.get('min_budget', 0)
    max_budget = data.get('max_budget', 0)

    # Calculate realistic price
    predicted_price = calculate_realistic_price(location, property_type, min_budget, max_budget)

    # Mock filtering of boxes data based on search criteria
    filtered_boxes = {
        "owner_properties": {
            "count": 4047,
            "description": "Direct from owners",
            "image_url": "/static/owner_properties.jpg"
        },
        "projects": {
            "count": 49,
            "description": "New developments",
            "image_url": "/static/projects.jpg"
        },
        "budget_homes": {
            "count": 435,
            "description": "Affordable options",
            "image_url": "/static/budget_homes.jpg"
        },
        "premium_properties": {
            "count": 123,
            "description": "Luxury listings",
            "image_url": "/static/premium_properties.jpg"
        }
    }

    # Filter boxes based on budget range
    if min_budget > 0 or max_budget > 0:
        if max_budget > 0 and max_budget <= 3000000:
            filtered_boxes["budget_homes"]["count"] = 435
            filtered_boxes["owner_properties"]["count"] = 2800
        elif max_budget > 0 and max_budget <= 5000000:
            filtered_boxes["budget_homes"]["count"] = 320
            filtered_boxes["owner_properties"]["count"] = 2200
        elif max_budget > 0 and max_budget > 5000000:
            filtered_boxes["premium_properties"]["count"] = 89
            filtered_boxes["projects"]["count"] = 35

    return jsonify({
        "predicted_price": predicted_price,
        "boxes": filtered_boxes
    })

# Simple in-memory user store for demo purposes
users = {}

@app.route('/login', methods=['GET'])
def login_page():
    return render_template('auth.html')

@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    if email in users:
        return jsonify({"success": False, "message": "User already exists"})
    users[email] = generate_password_hash(password)
    return jsonify({"success": True, "message": "Signup successful"})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    if email not in users or not check_password_hash(users[email], password):
        return jsonify({"success": False, "message": "Invalid credentials"})
    session['user'] = email
    return jsonify({"success": True, "message": "Login successful"})

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Run the app on all interfaces to allow external access if needed
    app.secret_key = 'your_secret_key_here'
    app.run(host='0.0.0.0', port=5000, debug=True)
