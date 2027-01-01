# Dashboard quick start (Windows / VS Code)

Open this folder in VS Code. In the terminal, with your virtual environment active:

    python -m pip install -r requirements.txt
    python src/train.py demo_data
    python app.py

Open http://127.0.0.1:5000 in your browser. Keep the terminal running.
Upload demo_data/video/0.pcap (or another demo capture) to see predictions.
Stop with Ctrl+C.

Training overwrites models/model.joblib and stores grouped cross-validation metrics
for the dashboard. Retrain in your environment if the supplied model cannot load.
The included model was supplied by the user; only load trusted joblib models.
Demo data is synthetic and its accuracy is not real-world performance.
For real data, follow README.md and run python src/train.py (this replaces the model).
Only analyze captures you have permission to use. This local demo is not a public service.
