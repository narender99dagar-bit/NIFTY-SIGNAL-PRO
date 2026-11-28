from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>NIFTY SIGNAL PRO</title>
<style>
body {background:#101827;color:white;font-family:Arial;text-align:center;padding:20px}
.card {background:#1e293b;padding:25px;border-radius:15px;max-width:500px;margin:auto}
h1 {color:#38bdf8}
input {padding:12px;width:80%;margin:8px}
button {padding:12px 25px;background:#38bdf8;border:0;border-radius:8px;cursor:pointer}
.result {font-size:22px;margin:15px}
</style>
</head>
<body>
<h1>NIFTY SIGNAL PRO</h1>
<div class="card">
<h2>5 Minute Signal Calculator</h2>
<form method="POST">
<input name="price" type="number" step="0.05" placeholder="NIFTY Price" required><br>
<input name="ema9" type="number" step="0.05" placeholder="EMA 9" required><br>
<input name="ema21" type="number" step="0.05" placeholder="EMA 21" required><br>
<input name="rsi" type="number" step="0.1" placeholder="RSI" required><br>
<input name="vwap" type="number" step="0.05" placeholder="VWAP" required><br>
<button type="submit">Calculate Signal</button>
</form>

{% if signal %}
<hr>
<div class="result">{{ signal }}</div>
<p>Entry: {{ entry }}</p>
<p>Target: {{ target }}</p>
<p>Stop Loss: {{ sl }}</p>
{% endif %}

<p>DEMO MODE - LIVE DATA NOT CONNECTED</p>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    data = {}

    if request.method == "POST":
        price = float(request.form["price"])
        ema9 = float(request.form["ema9"])
        ema21 = float(request.form["ema21"])
        rsi = float(request.form["rsi"])
        vwap = float(request.form["vwap"])

        signal = "NO TRADE"
        entry = target = sl = "--"

        if ema9 > ema21 and rsi > 50 and price > vwap:
            signal = "BUY CE (DEMO)"
            entry = round(price, 2)
            target = round(price + 40, 2)
            sl = round(price - 20, 2)

        elif ema9 < ema21 and rsi < 50 and price < vwap:
            signal = "BUY PE (DEMO)"
            entry = round(price, 2)
            target = round(price - 40, 2)
            sl = round(price + 20, 2)

        data = {"signal": signal, "entry": entry, "target": target, "sl": sl}

    return render_template_string(HTML, **data)

if __name__ == "__main__":
    app.run(debug=True)