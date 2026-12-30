# Sources — Reel Expert preview

## English 15s head-talk — BLOCKED (no usable source found, 2026-12-29)

No deliverable was produced for the English reel. Reason: no free-license
stock clip with a person speaking English to camera **with audible speech**
could be found on Pexels, Pixabay, or Coverr after genuine tries (below).
Per instructions, silent stock was not faked as English speech (no added
voiceover/TTS over a silent talking head, no spliced voice).

### What was tried

**Pexels (Pexels License, free)** — direct `.mp4` files resolved via
`https://www.pexels.com/download/video/<id>/` redirects to
`videos.pexels.com/video-files/...`, then probed with ffprobe/ffmpeg
(audio stream presence + volumedetect) and, where audio existed,
transcribed with faster-whisper (small, English detection).

- ~90 talking/speaking candidates probed across: man/woman talking to
  camera, podcast/interview, conference speaker, teacher, reporter,
  singing, motivational, "talking head" and "english motivation" search
  pages. Examples (all vertical unless noted, all silent):
  - https://www.pexels.com/video/a-man-talking-to-the-camera-8136210/ (1080x1920, 12.8s, no audio stream)
  - https://www.pexels.com/video/woman-looking-at-camera-and-speaking-8135208/ (1080x1920, 13.2s, no audio stream)
  - https://www.pexels.com/video/engaging-public-speaking-at-business-conference-41312224/ (1080x1920, 14.0s, no audio stream)
  - https://www.pexels.com/video/man-sitting-while-talking-4994156/ (2160x3840, 10.1s, no audio stream)
  - Teacher in classroom, EXAM board, 1080x1920, 15.1s (video 7092079):
    AAC track present but digital silence (max_volume -91.0 dB).
  - Meeting/presentation 7441390 and conference 17017654: AAC track
    present, also -91.0 dB silence.
- Root cause confirmed: Pexels help centre states **all videos on Pexels
  are published without audio** —
  https://help.pexels.com/hc/en-us/articles/43126081204505-Why-is-there-no-audio-on-my-video
- Only real English speech found on Pexels was a text-animation clip
  (video 11895738, 1920x1080, 9.0s): ASR "You got this, man!" at
  3.64–5.16s over a "YOU GOT THIS" graphic. No person/head-talk, so it
  does not meet the brief and was not used.

**Coverr (Coverr royalty-free / free commercial rights)** — 14
speaking/vlog/video-call clips downloaded/probed from `cdn.coverr.co`
(e.g. girl recording a vlog on the terrace 4373, girl recording a vlog
4245, camera recording a girl talking 3371, woman talking on a video
call 1550): every file was video-only, no audio stream.

**Pixabay (Pixabay Content License)** — Pixabay video pages are not
indexed by web search for talking/speaking queries, and
`pixabay.com` page fetch was blocked by policy in this environment, so
no Pixabay talking-head clip could be located/verified through allowed
routes. A few unrelated Pixabay CDN files found via search did carry
audio tracks, so Pixabay remains the most promising route if searched
in a real browser.

### What would unblock this

Any one of:
1. A Pixabay (or other free-license) talking-head clip **with speech
   audio**, found via a live browser search on pixabay.com, or
2. Permission to widen sources beyond Pexels/Pixabay/Coverr (e.g.
   Wikimedia Commons / Internet Archive CC-licensed English speech), or
3. A user-supplied English talking video file.

Once a source with real English speech exists, the edit can proceed as
briefed: Kinetic Gold, Baloo/Inter, hero-word captions from ASR,
prop/B-roll beats, music+SFX ducking, -14 LUFS, 1080x1920, ~15s.

## English 15s head-talk — DELIVERED (widened sources, 2026-12-29)

**Source used:** "Mark Carney speaking about climate action and energy
security in Calgary, 15 May 2026.webm" — Wikimedia Commons.
- Page: https://commons.wikimedia.org/wiki/File:Mark_Carney_speaking_about_climate_action_and_energy_security_in_Calgary,_15_May_2026.webm
- Direct file: https://upload.wikimedia.org/wikipedia/commons/5/56/Mark_Carney_speaking_about_climate_action_and_energy_security_in_Calgary%2C_15_May_2026.webm
- License (verified via Commons API extmetadata): **CC BY 4.0**
  (https://creativecommons.org/licenses/by/4.0), author Jason Hargrove
  (User:Jasonhargrove), own work. Attribution required if published.
- Original: 1080x1920 vertical, 22.47s, VP9 + Opus audio, face clearly
  visible, audible English speech (mean -36.8 dB, max -12.8 dB).
  Burned-in subtitles in the lower ~27% were cropped out in the reframe.
- Segment used: 8.0–22.47s ("creating a better future for our kids and
  grandkids, including, I very much strongly am going to stress this,
  including with respect to the environment, because this is climate
  action alongside providing energy security and bright future for our
  kids") — ASR (faster-whisper small, en p=1.0) + engine ASR, captions =
  actual speech only, last frame held to 15.13s.
- Edit: Reel Expert FREE engine, Kinetic Gold, 1080x1920, hero-word
  captions, globe prop beat (environment), full-bg blurred B-roll +
  bulb prop beat (energy security), music+SFX (20 cues), -13.99 LUFS.
- Outputs: english-15s-reel.mp4, english-proof.jpg, english-cover.jpg,
  english-preview.gif (480px, 6.4MB).

Also checked: Commons Royal Society Hannah Cloke interview (CC BY 3.0,
10m26s landscape), Andrew Yang interview (CC BY 3.0) — not needed once
the vertical CC BY 4.0 clip was verified. Internet Archive
advancedsearch API returned a backend Elasticsearch error.

## Product selling reel — 60s (added 2026-12-31)

Creator-supplied finished reel (Live Shopping summer cotton shirt,
580 taka price beat, colour grid, ORDER NOW end card), 1080x1920,
60.1s. Preview assets derived from it: `product-preview.gif`
(highlight beats), `product-cover.jpg`, `product-proof.jpg`
(8-frame contact sheet) and `product-reel.mp4` (720x1280 compressed
full reel for the repo; original kept by the creator).
