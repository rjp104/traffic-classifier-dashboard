from pathlib import Path
import sys, tempfile
from flask import Flask, render_template, request
import joblib
import pandas as pd

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "src"))
from features import extract

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024
MODEL = BASE / "models" / "model.joblib"

@app.route("/", methods=["GET", "POST"])
def index():
    rows, error, summary, evaluation = [], None, {}, None
    saved = None
    if MODEL.exists():
        try:
            saved = joblib.load(MODEL)
            evaluation = saved.get("evaluation")
        except Exception:
            error = "Could not load the model. Retrain it in this environment."
    else:
        error = "No model found. Train a model first."
    if request.method == "POST":
        upload = request.files.get("capture")
        if not saved:
            pass
        elif not upload or not upload.filename:
            error = "Choose a PCAP file."
        elif Path(upload.filename).suffix.lower() not in (".pcap", ".pcapng"):
            error = "Choose a .pcap or .pcapng file."
        else:
            try:
                with tempfile.TemporaryDirectory() as tmp:
                    path = Path(tmp) / ("capture" + Path(upload.filename).suffix.lower())
                    upload.save(path)
                    df = pd.DataFrame(extract(path))
                if df.empty:
                    error = "No usable flows (TCP/UDP with at least 5 packets)."
                else:
                    probs = saved["model"].predict_proba(df[saved["columns"]])
                    for flow, p in zip(df.flow, probs):
                        i = int(p.argmax())
                        rows.append({"flow": flow, "label": str(saved["model"].classes_[i]), "confidence": round(float(p[i])*100, 1)})
                    for row in rows:
                        summary[row["label"]] = summary.get(row["label"], 0) + 1
            except Exception as exc:
                app.logger.exception("Capture processing failed")
                error = "Could not process this capture. Check the file and model compatibility."
    return render_template("index.html", rows=rows, error=error, summary=summary, evaluation=evaluation)

@app.errorhandler(413)
def too_large(e):
    return "File too large (maximum 16 MB).", 413

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
