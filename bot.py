import os
from flask import Flask, request

app = Flask(__name__)
PAPER_MODE = True
RISK_PERCENT = 1.0
ACCOUNT_BALANCE = 1000

def calc_qty(entry, sl):
    risk = ACCOUNT_BALANCE * (RISK_PERCENT / 100)
        diff = abs(entry - sl)
            if diff == 0:
                    return 0
                        return round(risk / diff, 3)

                        @app.route('/webhook', methods=['POST'])
                        def webhook():
                            d = request.json
                                print(d)
                                    symbol = d.get('symbol', 'BTCUSDT')
                                        model = d.get('model', 'NORMAL')
                                            entry = float(d.get('price', 0))
                                                sl = float(d.get('sl', 0))
                                                    tp = float(d.get('tp', 0))
                                                        if entry == 0 or sl == 0:
                                                                return "NO SL", 400
                                                                    qty = calc_qty(entry, sl)
                                                                        print(model, symbol, entry, sl, tp, qty)
                                                                            return "OK", 200

                                                                            @app.route('/', methods=['GET'])
                                                                            def home():
                                                                                return "PLUTO BOT RUNNING"

                                                                                if __name__ == '__main__':
                                                                                    port = int(os.environ.get("PORT", 5000))
                                                                                        app.run(host='0.0.0.0', port=port)
                            d = request.json
                                print(f"SIGNAL: {d}")
                                    symbol = d.get('symbol', 'BTCUSDT')
                                        model = d.get('model', 'NORMAL')
                                            entry = float(d.get('price', 0))
                                                sl = float(d.get('sl', 0))
                                                    tp = float(d.get('tp', 0))
                                                        if entry == 0 or sl == 0:
                                                                return "NO SL", 400
                                                                    qty = calc_qty(entry, sl)
                                                                        print(f"Model:{model} | {symbol} @ {entry} | SL:{sl} TP:{tp} | Qty:{qty} | Risk 1%")
                                                                            if PAPER_MODE:
                                                                                    print("PAPER MODE - No real order")
                                                                                        return "OK", 200

                                                                                        @app.route('/', methods=['GET'])
                                                                                        def home():
                                                                                            return "PLUTO BOT RUNNING - PAPER_MODE=" + str(PAPER_MODE)

                                                                                            if __name__ == '__main__':
                                                                                                port = int(os.environ.get("PORT", 5000))
                                                                                                    app.run(host='0.0.0.0', port=port)