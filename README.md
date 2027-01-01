# Encrypted Traffic Classifier

Guesses the type of traffic (browsing, video, VoIP and so on) from packet sizes, timing and direction, without decrypting anything.

## Run the demo (Python 3.9+)
    pip install -r requirements.txt
    python src/make_demo_data.py
    python src/train.py demo_data
    python src/predict.py demo_data/video/0.pcap

Demo data is artificial and very easy to separate. **Do not report its accuracy as a result.**

## Use real traffic
1. Capture one activity at a time with Wireshark, with other apps closed.
2. Save files as `data/<label>/name.pcap`, at least 3 per label (aim for many more).
3. Run `python src/train.py`, then `python src/predict.py new_capture.pcap`.

A public alternative is the ISCX VPN-nonVPN dataset from the University of New Brunswick.

Capture only your own traffic, or traffic you have permission to record.

## Files
- `src/features.py`: builds flows and their statistics
- `src/train.py`: cross-validates a Random Forest and saves it
- `src/predict.py`: labels the flows in a capture
- `src/make_demo_data.py`: creates test captures

## Limitations and next steps
- Background traffic in a capture gets the folder's label, so filter it out.
- It always picks a known label, even for unfamiliar traffic.
- Next: live capture, a web dashboard, and a comparison with XGBoost or a 1D CNN.
