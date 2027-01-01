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
    # state["count"] = default_count
    return state["count"]


HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Counter Demo App</title>
  <style>
    * { box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
      margin: 0;
      padding: 1.5rem;
      background: #f5f5f4;
      color: #1c1917;
    }
    .panel {
      width: 100%;
      max-width: 340px;
      background: #ffffff;
      border: 1px solid #e7e5e4;
      border-radius: 10px;
      padding: 1.75rem;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
    }
    .header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 1.5rem;
      padding-bottom: 0.75rem;
      border-bottom: 1px solid #f0efed;
    }
    h1 {
      font-size: 0.9rem;
      font-weight: 600;
      margin: 0;
      color: #44403c;
      letter-spacing: -0.01em;
    }
    .tag {
      font-size: 0.72rem;
      color: #78716c;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    }
    #count {
      font-size: 4rem;
      font-weight: 600;
      line-height: 1;
      text-align: center;
      font-variant-numeric: tabular-nums;
      margin: 1rem 0 1.75rem;
      color: #1c1917;
    }
    .controls {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.625rem;
    }
    button {
      font-family: inherit;
      font-size: 1.15rem;
      font-weight: 500;
      padding: 0.65rem 1rem;
      border-radius: 6px;
      cursor: pointer;
      border: 1px solid #d6d3d1;
      background: #ffffff;
      color: #1c1917;
      transition: background 0.12s ease, border-color 0.12s ease;
    }
    button:hover { background: #fafaf9; border-color: #a8a29e; }
    button:active { background: #e7e5e4; }
    button.primary {
      background: #1c1917;
      border-color: #1c1917;
      color: #ffffff;
    }
    button.primary:hover { background: #292524; }
    button.primary:active { background: #0c0a09; }
    .reset-row {
      margin-top: 0.625rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    button.reset {
      font-size: 0.85rem;
      padding: 0.35rem 0.5rem;
      border: none;
      background: transparent;
      color: #78716c;
    }
    button.reset:hover { color: #1c1917; background: transparent; text-decoration: underline; }
    .hint {
      font-size: 0.72rem;
      color: #a8a29e;
    }
  </style>
</head>
<body>
  <main class="panel">
    <div class="header">
      <h1>Counter Demo App</h1>
      <span class="tag">v1.0</span>
    </div>
    <div id="count">{{ count }}</div>
    <div class="controls">
      <button type="button" aria-label="Decrease" onclick="act('/decrement')">&minus;</button>
      <button type="button" class="primary" aria-label="Increase" onclick="act('/increment')">+</button>
    </div>
    <div class="reset-row">
      <span class="hint">Keys: &minus; / +, R to reset</span>
      <button type="button" class="reset" onclick="act('/reset')">Reset</button>
    </div>
  </main>
  <script>
    async function act(path) {
      const res = await fetch(path, { method: 'POST' });
      const data = await res.json();
      document.getElementById('count').textContent = data.count;
    }
    document.addEventListener('keydown', (e) => {
      if (e.key === '+' || e.key === '=' || e.key === 'ArrowUp') act('/increment');
      if (e.key === '-' || e.key === '_' || e.key === 'ArrowDown') act('/decrement');
      if (e.key.toLowerCase() === 'r') act('/reset');
    });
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