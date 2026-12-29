# Reel Expert Skills FREE — Setup on Windows

One style (Kinetic Gold), Python + ffmpeg. No Node.js needed.

## Requirements
- Windows 10/11, Python 3.9+, ffmpeg on PATH, internet on first run (~1 GB downloads).
- An AI agent that can run shell commands and view images.

## Step 1 — Install Python
Download Python 3.9+ from python.org and tick **"Add python.exe to PATH"**.
Check: `python --version` (on Windows the command is usually `python`, not `python3`).

## Step 2 — Install ffmpeg
`winget install ffmpeg`, then check `ffmpeg -version`. If winget is
unavailable, download a build from ffmpeg.org, unzip it and add its
`bin` folder to PATH. Reopen PowerShell afterwards.

## Step 3 — Unzip and create a virtual environment
Unzip the pack, open PowerShell in the pack folder, then:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```
Do not install packages into system Python. Activate the venv in every
new terminal (prompt shows `(.venv)`), or call `.venv\Scripts\python.exe`
directly. If PowerShell blocks Activate.ps1, use Command Prompt with
`.venv\Scripts\activate.bat`, or run
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

## Step 4 — Install packages
```powershell
pip install numpy==1.26.4 "opencv-python-headless==4.10.*"
pip install scipy pillow onnxruntime sherpa-onnx soundfile playwright
playwright install chromium
```

## Step 5 — Engine setup
In Git Bash (activate with `source .venv/Scripts/activate`):
```bash
bash engine/scripts/setup.sh
```
It checks ffmpeg/Python, installs anything missing, ensures the
Playwright Chromium browser, and downloads the speaker matte model.
Safe to run again.

## Step 6 — First test edit
Use a short talking video (30-60 s), venv active, from the pack root:
```powershell
python engine/scripts/reel.py VIDEO.mp4 --lang bn --style kinetic --accent gold --out job
python engine/scripts/review.py job/plan.json --analysis job/analysis.json
python engine/scripts/render.py job/plan.json job/final.mp4
```
Fix misheard words in `job/fix.txt` (`wrong=right` per line), re-run
`direct.py`, check `job/sheet.jpg` stills, then render.

## Accuracy notes
- Bangla recognition makes mistakes; always check captions before posting.
- Hero captions are not verbatim subtitles.
- Text behind the head needs headroom when filming.
- The agent never invents price/phone/claims; give those yourself.
