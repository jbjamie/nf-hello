from flask import Flask, request, jsonify
import os
import time

app = Flask(__name__)

START = time.time()
COUNT = 0

@app.get("/")
def home():
    return """
    <h1>Northflank container test OK</h1>
    <p>Try: <code>/api/hello?name=YourName</code></p>
    <form action="/api/hello" method="get">
      <input name="name" placeholder="Your name">
      <button>Send</button>
    </form>
    """

@app.get("/api/hello")
def hello():
    global COUNT
    COUNT += 1
    name = request.args.get("name", "world")
    return jsonify({
        "message": f"Hello, {name}!",
        "request_count": COUNT,
        "uptime_seconds": round(time.time() - START, 2),
        "pod": os.getenv("HOSTNAME", "unknown"),
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)