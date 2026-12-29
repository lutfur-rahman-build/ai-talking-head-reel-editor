# Reel Expert Skills FREE — Setup on Mac

One style (Kinetic Gold), Python + ffmpeg. No Node.js needed.

## Requirements
- macOS, Python 3.9+, ffmpeg, internet on first run (~1 GB downloads).
- An AI agent that can run shell commands and view images.

## Step 1 — Install Python and ffmpeg
With Homebrew (recommended):
```bash
brew install python ffmpeg
python3 --version
ffmpeg -version
```

## Step 2 — Unzip and create a virtual environment
Unzip the pack, open Terminal in the pack folder, then:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```
Do not install packages into system Python. Activate the venv in every
new terminal (prompt shows `(.venv)`), or call `.venv/bin/python` directly.

## Step 3 — Install packages
```bash
pip install numpy==1.26.4 "opencv-python-headless==4.10.*"
pip install scipy pillow onnxruntime sherpa-onnx soundfile playwright
playwright install chromium
```

## Step 4 — Engine setup
```bash
bash engine/scripts/setup.sh
```
It checks ffmpeg/Python, installs anything missing, ensures the
Playwright Chromium browser, and downloads the speaker matte model.
Safe to run again.

## Step 5 — First test edit
Use a short talking video (30-60 s), venv active, from the pack root:
```bash
python3 engine/scripts/reel.py VIDEO.mp4 --lang bn --style kinetic --accent gold --out job
python3 engine/scripts/review.py job/plan.json --analysis job/analysis.json
python3 engine/scripts/render.py job/plan.json job/final.mp4
```
Fix misheard words in `job/fix.txt` (`wrong=right` per line), re-run
`direct.py`, check `job/sheet.jpg` stills, then render.

## Accuracy notes
- Bangla recognition makes mistakes; always check captions before posting.
- Hero captions are not verbatim subtitles.
- Text behind the head needs headroom when filming.
- The agent never invents price/phone/claims; give those yourself.
