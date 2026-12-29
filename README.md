<p align="center">
  <img src="assets/banner.png" alt="Reel Expert Skills — FREE AI reel editor skill" width="100%">
</p>

# AI Talking Head Reel Editor — FREE AI Reel Editor Skill for Claude Code & AI Agents

**Reel Expert Skills** is a **free video editing skill** that turns a raw
**talking head video to reel** — a finished, ready-to-post vertical
1080×1920 MP4 — without touching a timeline. Give this **AI reel editor
skill** to Claude Code (or another AI agent that can run shell commands
and view images), point it at your talking-head clip, approve the preview
stills, and collect the finished reel.

It is built Bangla-first: word-timed **Bangla captions** in Baloo Da 2,
big gold-gradient **kinetic captions** timed to your voice, **text behind
speaker** beats, B-roll imagery with motion, 3D props, maps, sound
effects and music ducking. English and Banglish work too.

> বাংলা গাইড: [START-HERE-BN.md](START-HERE-BN.md) ·
> [README-BN.md](README-BN.md)

## Demo

| Bangla reel | English reel |
| --- | --- |
| ![Bangla preview](preview/bangla-preview.gif) | ![English preview](preview/english-preview.gif) |
| Full Bangla reel MP4 — see Releases | English 15s reel MP4 — see Releases |

Cover images for both demos are in the [`preview/`](preview/) folder.

## Features

- **Talking-head to finished reel** — one raw clip in, one polished
  1080×1920 MP4 out. No timeline editing, no manual caption typing.
- **Kinetic captions** — big hero words timed word-by-word to your voice,
  gold-gradient on footage and on graphic scenes.
- **Bangla captions** in **Baloo Da 2** (bundled), exact text rendered in
  code — never garbled by AI image generation.
- **Text behind speaker** — hero text sits behind your head where the
  framing gives it headroom; your face is never covered.
- **B-roll with motion** — a caption-matching image behind or between the
  text lines, with slow zoom/pan (see the B-roll rule below).
- **3D props, maps, sound effects, music ducking** — voice stays clear
  above the music, loudness normalised to −14 LUFS.
- **Preview-still approval gate** — you see and approve stills before the
  final render, so nothing posts unseen.
- **No invented facts** — the agent never makes up a price, phone number,
  discount, delivery or COD claim. Those come only from you.
- **Correction workflow** — fix any misheard word in a plain-text file and
  re-render; captions are hero-word style, not verbatim subtitles.

## One style: Kinetic Gold

This free edition ships exactly **one style — Kinetic Gold**: dark
brown/maroon graphic scenes, gold-gradient hero text, Baloo Da 2 Bangla
hero font. One style, done properly, free. If you ask the agent for a
different style it will tell you it is not in this pack and offer Kinetic
Gold instead.

## The B-roll rule

Every edit follows the same B-roll rule, so graphic beats never look flat:

1. **The agent asks for your assets first**, upfront, once — product
   photos or B-roll clips if you have them.
2. **If you have none, the AI generates one** — an image matching the
   spoken caption at that beat (no text, letters or logos baked into the
   image), with slow zoom/pan motion added.
3. **Full background or icon between text** — every graphic/B-roll beat
   carries either a full background/crop image behind the text, or a
   product/icon image between the text lines.
4. **No flat text-only scenes**, and no floating glass labels over the
   captions. The frame stays clean: speaker or B-roll, hero text, and a
   prop only when it helps.

## Quickstart (Windows & Mac — 4 steps)

1. **Download and unzip** this repo (green **Code** button → **Download
   ZIP**, or the release ZIP), keeping the folder structure as-is.
2. **Extract the bundled assets** (icons, fonts, sounds, music ship
   as a zip in the root): `python tools/extract-assets.py`
   It puts every file in place and prints "Assets ready".
3. **Open your AI agent** — Claude Code, the Claude app with code
   execution, or another agent that can run shell commands and view
   images — in the unzipped folder.
4. **Point it at the skill and your video:**

   > Read `SKILL.md` in this folder and follow it. Here is my video:
   > `my-video.mp4`

   The agent asks its questions once, upfront (including B-roll assets),
   shows preview stills for your approval, then renders the final MP4.

First-time setup (Python, ffmpeg, first-run downloads) is in
[`docs/setup-windows.md`](docs/setup-windows.md) and
[`docs/setup-mac.md`](docs/setup-mac.md). Bangla quick start:
[START-HERE-BN.md](START-HERE-BN.md).

## Requirements

- A **Windows or Mac computer** — a phone alone cannot run this pack.
- **Claude Code, the Claude app with code execution, or another AI agent**
  that can run shell commands and view images.
- Python 3.9+ and ffmpeg (setup guides linked above).
- Internet on first run and roughly 1 GB of first-run downloads (speech
  and speaker-matte models). Rendering itself runs locally and takes
  minutes, not seconds.

## Folder map

```text
ai-talking-head-reel-editor/
├── SKILL.md              <- master skill file. Point your agent here.
├── README.md             <- this file (English)
├── README-BN.md          <- Bangla guide
├── START-HERE-BN.md      <- Bangla quick start
├── CHANGELOG.md
├── LICENSE               <- free-use licence (read this)
├── assets/               <- banner images
├── preview/              <- demo GIFs, covers and full demo reels
├── docs/                 <- setup, style guide, FAQ, troubleshooting
├── engine/               <- the Kinetic Gold editing engine
└── licenses/             <- third-party licence texts and legal notices
```

## FAQ

**Is it really free?**
Yes — free for personal content creation: your own videos and client
work. Videos you create are yours to use commercially. See
[LICENSE](LICENSE).

**Which AI agents does it work with?**
Claude Code, the Claude app with code execution, or any agent that can
run shell commands and view images. This is a **Claude Code skill** first,
but it is not locked to one vendor.

**Do I need a computer?**
Yes — Windows or Mac. A phone alone cannot run this pack.

**What languages does it support?**
Bangla first (Baloo Da 2 hero font), plus English, Banglish and other
languages the speech model and fonts cover.

**Will the Bangla captions be perfect?**
Speech recognition can mishear words. There is a plain-text correction
workflow, and you approve preview stills before rendering — always check
names, prices and numbers before posting.

**Will it invent a price, discount or phone number?**
No. The agent is instructed never to invent price, phone, discount,
delivery, COD, guarantee or claims. Those come only from you.

**Why is there no text behind my head?**
It needs headroom. If your head fills the frame, captions sit below
instead. Leave space above and around your head when filming.

**How long does a render take?**
Minutes, not seconds. The first run also downloads about 1 GB of models.

**Can I resell or re-upload this pack?**
No. Copying this skill to sell, resell, repackage or re-upload it as a
product is prohibited — send people to this repo instead. See
[LICENSE](LICENSE).

More answers: [`docs/FAQ.md`](docs/FAQ.md) ·
Setup trouble: [`docs/troubleshooting.md`](docs/troubleshooting.md)

## Licence summary

- **Free for personal content creation** — your own brand and client
  videos. Videos you create are yours, commercially, no credit required.
- **Do not copy, sell, resell, repackage or re-upload this pack**, and do
  not pass it off as your own product. If someone wants it, send them to
  this repo.
- Keep the licence files and the creator signature intact in every copy.
- Third-party components keep their own licences — the legal texts are in
  [`licenses/`](licenses/) and must stay intact. They cover those
  components only; they do not grant rights to redistribute this whole
  pack.

Full text: [LICENSE](LICENSE) (English + বাংলা summary).

## Talking head reel editing

Looking for a **talking-head reel skill**? This free **talking head reel
editor** handles the whole **talking head reel editing** workflow for you:
give the agent one raw talking-head clip and it returns a finished vertical
reel with word-timed captions, B-roll, 3D props, sound effects and music.
It is made for **talking head reels for Instagram**, YouTube Shorts and
TikTok — the kind of **talking head video reels** creators post every day —
in Bangla, English or Banglish, without manual timeline editing.

## Topics / tags

`ai-reel-editor` · `claude-code-skill` · `ai-agent-skill` ·
`video-editing` · `bangla-captions` · `kinetic-captions` ·
`talking-head-video` · `text-behind-speaker` · `b-roll` ·
`vertical-video` · `reels` · `shorts` · `bangla` · `free`

---

*Reel Expert Skills — FREE edition (Kinetic Gold). Talking-head video →
premium reel, with Bangla + English captions.*

## Contributing

Contributions are welcome — if you can make it better, open a pull request!
