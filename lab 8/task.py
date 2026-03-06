from flask import Flask, request, render_template_string
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# Your Twelve Data API key
API_KEY = "13d8ad1286a54f4eb90a5cfd4f7e0146"
BASE_URL = "https://api.twelvedata.com"

# Root route: Dashboard
@app.route("/", methods=["GET"])
def dashboard():
    symbol = request.args.get("symbol", "AAPL").upper()
    
    # Fetch real-time quote
    quote_url = f"{BASE_URL}/quote?symbol={symbol}&apikey={API_KEY}"
    quote_data = requests.get(quote_url).json()
    
    # Fetch OHLCV history (last 7 days)
    history_url = f"{BASE_URL}/time_series?symbol={symbol}&interval=1day&outputsize=7&apikey={API_KEY}"
    history_data = requests.get(history_url).json()
    
    # Fetch company profile
    profile_url = f"{BASE_URL}/profile?symbol={symbol}&apikey={API_KEY}"
    profile_data = requests.get(profile_url).json()
    
    # Prepare data safely
    quote_price = quote_data.get("price", "N/A")
    exchange = quote_data.get("exchange", "N/A")
    quote_time = quote_data.get("datetime", "N/A")
    
    history = history_data.get("values", [])
    history.reverse()  # show oldest first
    
    profile_name = profile_data.get("name", "N/A")
    profile_sector = profile_data.get("sector", "N/A")
    profile_industry = profile_data.get("industry", "N/A")
    profile_website = profile_data.get("website", "#")
    
    html = """
    <html>
    <head>
        <title>Stock Dashboard</title>
        <style>
            body { font-family: Arial; margin: 30px; background: #f0f2f5; }
            h1 { color: #2c3e50; }
            input, button { padding: 10px; font-size: 16px; margin-right: 10px; }
            .card { background: #fff; padding: 20px; margin: 20px 0; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);}
            table { border-collapse: collapse; width: 100%; }
            th, td { border: 1px solid #ddd; padding: 8px; text-align: center; }
            th { background-color: #2980b9; color: white; }
            a { color: #2980b9; text-decoration: none; }
        </style>
    </head>
    <body>
        <h1>🚀 Stock Dashboard</h1>
        <form method="get">
            <input type="text" name="symbol" placeholder="Enter Stock Symbol" value="{{symbol}}" required>
            <button type="submit">Get Data</button>
        </form>
        
        <div class="card">
            <h2>Real-time Quote for {{symbol}}</h2>
            <p>Price: {{quote_price}}</p>
            <p>Exchange: {{exchange}}</p>
            <p>Timestamp: {{quote_time}}</p>
        </div>
        
        <div class="card">
            <h2>OHLCV History (Last 7 Days)</h2>
            <table>
                <tr>
                    <th>Date</th><th>Open</th><th>High</th><th>Low</th><th>Close</th><th>Volume</th>
                </tr>
                {% for day in history %}
                <tr>
                    <td>{{day.datetime}}</td>
                    <td>{{day.open}}</td>
                    <td>{{day.high}}</td>
                    <td>{{day.low}}</td>
                    <td>{{day.close}}</td>
                    <td>{{day.volume}}</td>
                </tr>
                {% endfor %}
            </table>
        </div>
        
        <div class="card">
            <h2>Company Profile</h2>
            <p>Name: {{profile_name}}</p>
            <p>Sector: {{profile_sector}}</p>
            <p>Industry: {{profile_industry}}</p>
            <p>Website: <a href="{{profile_website}}" target="_blank">{{profile_website}}</a></p>
        </div>
    </body>
    </html>
    """
    
    return render_template_string(html,
                                  symbol=symbol,
                                  quote_price=quote_price,
                                  exchange=exchange,
                                  quote_time=quote_time,
                                  history=history,
                                  profile_name=profile_name,
                                  profile_sector=profile_sector,
                                  profile_industry=profile_industry,
                                  profile_website=profile_website)

if __name__ == "__main__":
    app.run(debug=True)