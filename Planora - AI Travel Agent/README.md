# Planora — Agentic AI-Based Travel Planning Assistant

Planora is an agentic travel planning assistant built with Python, Streamlit, and a local Olama LLM (phi3). It integrates dataset-based tools (flights/hotels/places), the Open-Meteo API for weather, and a lightweight LangChain-style orchestration to produce optimized multi-day itineraries, budget estimates, and human-like explanations.

Highlights
- Agentic workflow that decides which tools to call (flights, hotels, places, weather, budget) and synthesizes results.
- Uses a local Olama LLM (phi3) via an HTTP endpoint (configurable).
- Streamlit UI with animations, clean palette, and a conversational flow that asks clarifying questions before planning.
- Tools work with local JSON datasets or remote URLs (you can point to files hosted on GitHub or any raw JSON URL).
- Outputs both machine-friendly JSON and a human-readable itinerary with reasoning.

Prerequisites
- Python 3.10+
- Olama phi3 running locally (or a hosted endpoint). Planora expects an HTTP-compatible endpoint; configure the host in the Streamlit UI or in app/config.
- Optional: large JSON datasets for flights/hotels/places (sample included in `app/data/`).

Installation
1. Clone or copy the project files to your machine.
2. Create a virtual environment:
   python -m venv .venv
   source .venv/bin/activate   (Linux/Mac)
   .venv\Scripts\activate      (Windows)
3. Install dependencies:
   pip install -r requirements.txt

Running
- Start Olama phi3 locally (you mentioned it is running already). Note the HTTP endpoint (default used by Planora: http://localhost:11434).
- Run the Streamlit app:
   streamlit run app/streamlit_app.py

Files & Structure
- app/streamlit_app.py — main Streamlit UI
- app/olama_client.py — Olama HTTP client wrapper
- app/tools.py — Flight, Hotel, Places, Weather, Budget tools (use local or remote JSON)
- app/agent.py — Orchestration: gathering inputs, calling tools, synthesizing with LLM
- app/utils.py — helpers (load JSON, pretty print)
- app/data/*.json — sample datasets (small examples to test)
- requirements.txt — Python packages list

Notes & Tips
- Datasets: You can point Planora to the Google Drive link you provided or to raw JSON hosted on GitHub — just provide the raw URL in the "Data Source" entries in the UI. For Google Drive public files, use a direct-download raw link or upload to a place that serves raw JSON.
- Olama: Planora uses a simple HTTP call pattern. If your Olama endpoint differs, set it in the UI or in the top of `streamlit_app.py`.
- UI: Streamlit + Lottie animations for a modern look. Tailwind is not used.
- Extensibility: Tools are modular; you can replace data loaders or add a booking API wrapper later.

If you'd like, I can:
- Package this as a GitHub repo and open an initial commit (I can provide the exact files here for you to copy).
- Expand dataset schemas or produce a test dataset that simulates more realistic flights/hotels/POIs.
- Add unit tests for key tools.

Now included below are the project files. Follow the README to run locally.