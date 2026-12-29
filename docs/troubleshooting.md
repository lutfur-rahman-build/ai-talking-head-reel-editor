# Reel Expert Skills FREE — Troubleshooting

## Setup and installation
### pip fails with a numpy uninstall error
You installed into system Python. Create and activate the venv
(see setup guides), then install inside it.
### "ffmpeg is missing" / ffmpeg not found
Install ffmpeg and make sure it is on PATH, then reopen the terminal.
Windows: `winget install ffmpeg`. Mac: `brew install ffmpeg`.
### Python not found, or wrong version
Install Python 3.9+; on Windows tick "Add python.exe to PATH" and use
`python` where the docs say `python3`.
### PowerShell blocks Activate.ps1
Use Command Prompt with `.venv\Scripts\activate.bat`, or run
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.
### Playwright Chromium download fails or hangs
Re-run `playwright install chromium` on a stable connection. If the
browser is already present it finishes quickly.
### First-run model download blocked
Speech/matte models download from GitHub/PyPI on first run. If your
network blocks them, retry on another network; without the speech
model you can still supply `--srt` or a script with word times.

## Transcription and captions
### Transcript is nonsense
Check `--lang` matches the spoken language (Bangla with English words
is still `bn`), then re-run.
### Names, prices, or numbers are wrong
Put corrections in `job/fix.txt` (`wrong=right` per line) and re-run
`direct.py`. Never let the agent guess a price or phone number.
### Bangla text looks garbled
Hero font must be Baloo Da 2 (bundled default). Do not render Bangla
hero text with an image generator; the engine typesets it exactly.
### Some speech has no caption
Hero captions show key words, not every word. That is by design.

## Picture problems
### Face covered by captions or graphics
Move the caption `y` down, shorten hero words, and check stills
before rendering. Clear every renderer WARNING.
### Text-behind-the-speaker does not appear
Needs headroom above the head and the matte model downloaded at
setup. Without it, headlines render in front — the edit still works.
### Graphic beat looks flat / text-only
It must not be: add a full background/crop image behind the text
(photo scene) or an icon/product image between the text lines
(props scene). See the B-roll rule in `SKILL.md`.
### Colours clash with clothes or background
Kinetic Gold is fixed in this free pack; reframe or relight the shot,
or adjust exact theme hex overrides in the plan.

## Sound problems
### Music too loud / voice buried
Lower `levels.music` in the plan; target -14 LUFS, voice on top.
### No sound in the final file
Check the source has audio and the render finished without errors;
re-render a short `--range` to test.

## Speed problems
### Render is very slow
Normal: minutes per minute of video. Render `--range 0-15`, `15-30`
in parts, or run in the background.
### Agent commands keep timing out
Tell the agent to run renders in the background and poll, instead of
one long blocking command.

## Still stuck?
Note your OS, the exact command, and the exact error message. Check
`docs/FAQ.md` and the setup guide for your OS first.
