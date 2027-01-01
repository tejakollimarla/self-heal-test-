from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# Simple in-memory counter
state = {"count": 0}


def increment():
    state["count"] += 1
    return state["count"]


def decrement():
    state["count"] -= 1
    return state["count"]


def reset_counter():
    state["count"] = 0
    return state["count"]


HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Self-Healing Demo Counter</title>
  <style>
    body {
      font-family: system-ui, -apple-system, sans-serif;
      display: flex; align-items: center; justify-content: center;
      min-height: 100vh; margin: 0; background: #0f172a; color: #f8fafc;
    }
    .card {
      background: #1e293b; padding: 2.5rem 3rem; border-radius: 16px;
      text-align: center; box-shadow: 0 20px 50px rgba(0,0,0,0.4);
    }
    h1 { font-size: 1.25rem; color: #94a3b8; margin: 0 0 1rem; }
    #count { font-size: 4.5rem; font-weight: 700; margin: 0.5rem 0 2rem; }
    .buttons { display: flex; gap: 0.75rem; justify-content: center; }
    button {
      font-size: 1.25rem; font-weight: 600; padding: 0.75rem 1.5rem;
      border: none; border-radius: 10px; cursor: pointer; color: #fff;
      transition: transform 0.1s ease;
    }
    button:active { transform: scale(0.95); }
    .dec { background: #ef4444; }
    .reset { background: #64748b; }
    .inc { background: #22c55e; }
  </style>
</head>
<body>
  <div class="card">
    <h1>Counter Demo App</h1>
    <div id="count">{{ count }}</div>
    <div class="buttons">
      <button class="dec" onclick="act('/decrement')">-</button>
      <button class="reset" onclick="act('/reset')">Reset</button>
      <button class="inc" onclick="act('/increment')">+</button>
    </div>
  </div>
  <script>
    async function act(path) {
      const res = await fetch(path, { method: 'POST' });
      const data = await res.json();
      document.getElementById('count').textContent = data.count;
    }
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML, count=state["count"])


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/count")
def get_count():
    return jsonify({"count": state["count"]})


@app.route("/increment", methods=["POST"])
def route_increment():
    return jsonify({"count": increment()})


@app.route("/decrement", methods=["POST"])
def route_decrement():
    return jsonify({"count": decrement()})


@app.route("/reset", methods=["POST"])
def route_reset():
    return jsonify({"count": reset_counter()})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)