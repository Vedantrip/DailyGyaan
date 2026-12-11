# Local News Dashboard — RSS backend fix

## Files
- `index_fixed.html`: your existing dashboard with the browser-side public proxy chain replaced by a call to your local backend.
- `main.py`: FastAPI service that fetches Bing News RSS and converts it to JSON.
- `requirements.txt`: Python dependencies.
- Keep your existing `sources.js` in the same folder as `index_fixed.html` if you have one. The dashboard also has built-in fallback sources.

## 1. Install Python dependencies
Open a terminal in this folder and run:

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Then:
```bash
pip install -r requirements.txt
```

## 2. Start the backend
In the same folder:
```bash
python main.py
```

You should see Uvicorn running at `http://127.0.0.1:8000`.

Check it in your browser:
- `http://127.0.0.1:8000/api/health`

It should return `{"status":"ok","service":"Local News RSS Backend"}`.

## 3. Start the dashboard
Do not double-click the HTML file. Open a second terminal in the same folder and run:

```bash
python -m http.server 5500
```

Then open:
`http://127.0.0.1:5500/index_fixed.html`

If you use VS Code, Live Server on port 5500 is also fine.

## 4. Troubleshooting
- If the dashboard says it cannot connect to the backend, make sure `python main.py` is still running.
- If port 8000 is already in use, close the other process or change the port in `main.py` and the endpoint URL in `index_fixed.html` together.
- If Bing itself is unavailable on your network, the backend will show a 502 error. This removes dependence on public CORS proxies, but cannot guarantee the upstream news provider is always online.
- Do not expose this development backend publicly without adding appropriate security, rate limiting, and deployment configuration.

## What changed
The UI and its existing source/sector/article filtering and export features are retained. RSS retrieval now happens server-side through your local FastAPI backend instead of four public browser-facing proxy services.
