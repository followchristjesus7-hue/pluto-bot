import os, re, json
from flask import Flask, request
app = Flask(__name__)
def calc_qty(entry, sl): return round(10 / abs(entry - sl), 3) if abs(entry - sl) != 0 else 0
@app.route('/webhook', methods=['POST'])
def webhook(): raw = request.get_data(as_text=True); m = re.search(r'\{.*\}', raw, re.S); d = json.loads(m.group(0)) if m else {}; print(d); entry = float(d.get('price', 0)); sl = float(d.get('sl', 0)); tp = float(d.get('tp', 0)); symbol = d.get('symbol', 'BTCUSDT'); model = d.get('model', 'NORMAL'); qty = calc_qty(entry, sl); print(model, symbol, entry, sl, tp, qty); return "OK", 200
@app.route('/', methods=['GET'])
def home(): return "PLUTO BOT RUNNING"
if __name__ == '__main__': app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))