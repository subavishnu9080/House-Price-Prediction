# Hunter Properties — Real Estate Listings & Smart Search (Python + ML)

## Project Summary

Build a responsive property listings index page modeled after a screenshot, backed by a Python web app and ML services: property price prediction, relevance ranking, and intelligent filters/recommendations.

## Goals & User Stories

* As a visitor, I can search properties by location, property type, and budget and see a polished index page with cards and hero search bar.
* As a visitor, I can view property counts (owner listings, projects, budget homes).
* As a user, I can get predicted price range for a property and AI recommendations (similar properties).
* As an admin, I can upload property data (CSV) and retrain the ML models.

## Tech Stack

* Backend: Flask
* ML: scikit-learn, LightGBM
* Database: SQLite
* Frontend: HTML + TailwindCSS + Jinja2
* Maps: Google Maps or Leaflet

## Setup Instructions

1. Create a virtual environment: `python -m venv venv`
2. Activate it: `venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`

## How to Load Sample Data

Run: `python scripts/load_data.py data/sample_data.csv`

## How to Train Model

Run: `python ml/train.py data/sample_data.csv`

## Run Locally

`python app.py`

## API Endpoints

* `GET /` — render index page
* `GET /api/search?q=<location>&type=Flat&min_budget=&max_budget=&page=` — returns paginated JSON of listings
* `GET /api/property/<id>` — property details + predicted price
* `POST /api/admin/upload` — CSV upload for bulk seed
* `POST /api/admin/retrain` — trigger model retrain
* `GET /api/predict` — predict price

## Development Plan

1. Week 1 — Project scaffold: Flask app, DB models, base templates, static layout for index page.
2. Week 2 — CRUD for properties, CSV upload/admin, search API, pagination.
3. Week 3 — ML: data cleaning script, feature engineering, train regression model, add `/predict` endpoint.
4. Week 4 — Relevance ranking and recommender; polish UI, map integration, testing, README + deploy.
