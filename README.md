# Brand Monitoring Tool

## Overview
This project is a Brand Monitoring Tool that scans online sources to detect brand mentions, fake domains, impersonations, and reputational risks.

## Features
- Brand keyword monitoring
- Google search-based scanning
- Fake domain detection using DNS
- Social media impersonation detection
- Risk classification (High, Medium, Low)
- Dashboard with chart visualization
- Search history tracking
- PDF report download
- Login system

## Tech Stack
Frontend: HTML, CSS, JavaScript  
Backend: Flask (Python)  
API: SerpAPI  
Libraries: TextBlob, dnspython, Chart.js  

## Setup Steps

1. Install dependencies:
pip install -r requirements.txt

2. Add your SerpAPI key in scanner.py

3. Run backend:
python app.py

4. Open login.html in browser

## Data Sources
- Google Search (via SerpAPI)

## Assumptions
- Uses top search results only
- Social media detection is simulated
- Requires internet connection

## Limitations
- Limited API usage
- No database (uses local storage)
- No real-time monitoring

## Improvements
- Add real-time alerts
- Use ML models for better classification
- Integrate real social media APIs
- Add database for storing results