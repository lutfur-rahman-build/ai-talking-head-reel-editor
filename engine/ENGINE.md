---
name: kinetic-gold-engine
description: Kinetic Gold reel engine (free edition, one style). Turns a talking video into a finished 1080x1920 reel with word-timed gold hero captions (Baloo Da 2), B-roll image with motion, 3D props, maps, SFX and music. Use via the master SKILL.md in the pack root.
---
<!-- built-by: github.com/lutfur-rahman-build | free-final | fp:acb0d351b895cc79 -->

# Kinetic Gold Engine

`SKILL` below is this folder. Work in your own directory; never write
inside `SKILL`. One style only: pass `--style kinetic --accent gold`.
Any other style is rejected by the engine in this free pack.

## Workflow
1. Setup once: `bash SKILL/scripts/setup.sh` (Windows: Git Bash; use
   `python` where `python3` is not found). Venv-first — see pack `docs/`.
2. First cut:
   `python3 SKILL/scripts/reel.py video.mp4 --lang bn --style kinetic --accent gold --out job`
   Pass what the user gave: `--logo`, `--photos folder`, `--topic`,
   `--script`, `--srt`, `--tighten`, `--home Bangladesh`.
   `--lang` is the language actually spoken (Bangla + English words = `bn`).
3. Fix words first: read `job/words.txt`, put corrections in
   `job/fix.txt` (`wrong=right`), re-run
   `python3 SKILL/scripts/direct.py job/analysis.json --out job/plan.json --style kinetic --accent gold --fix job/fix.txt`.
4. Direct: look at `job/sheet.jpg`, edit `job/plan.json`. Read
   `references/director.md` and `references/plan-format.md`.
   Gold theme preset and the B-roll rule are in the pack-root `SKILL.md`:
   graphic beats are never flat text-only — full background/crop image
   behind the text, or icon/product image between the text lines.
5. Review until no FIX lines and score 90+:
   `python3 SKILL/scripts/review.py job/plan.json --analysis job/analysis.json`
   plus stills via `render.py ... --stills 0.8,2.6,5.1`. Clear every WARNING.
6. Render: `python3 SKILL/scripts/render.py job/plan.json job/final.mp4`
   (about 5 min per minute of video on two cores; use `--range` parts
   or background runs if commands time out). Check frames + sound.

## Rules
1. Voice drives everything: hero words on/just before the spoken word, never late.
2. 1-3 big words per caption; the rest small in lead/tail. Never caption everything.
3. New picture every 1.5-4 s, about half speaker, half graphics.
4. Pictures match meaning; negatives look negative (red, dust, slam).
5. `rise` is the default animation; `letters`/`slam`/`wipe`/`count` on ~1 in 3.
6. Sound is automatic from the bundled library; a user sound pack via
   `python3 SKILL/scripts/sounds.py add FOLDER` is used first.
7. Never invent price, phone, discount or claims. Never present a
   generated picture as the user's real product, customer or place.

## Colour and pictures
Gold preset: hero `#FFF6C4`->`#FFB300` on footage, `#FFE98A`->`#E8930C`
on graphics, dark brown backgrounds `#201204`/`#3A2005`/`#0E0701`.
38 recolourable 3D props are bundled (`prop:name`): bell books
briefcase bulb burger calendar calendar2026 calendar2027 camera cash
chart chartdown chat clock coins cooler folder globe gradcap headset
hourglass house ice keyboard laptop lock magnifier mic nib passport
plane rocket rope shield shop target trophy wand.
`python3 SKILL/scripts/cutout.py photo.jpg item.png` turns a product
photo into a prop. Ask for B-roll assets upfront; if none, generate a
caption-matching image and add slow zoom/pan motion.

## If something fails
- Download blocked: use `--srt`/word times; without the matte model
  headlines render in front of the speaker and the edit still works.
- No headroom: caption at `y: 0.75`, or clip `fit: 0.82` + `headTop`.
- Source damage (fades/flicker) is in `analysis.json` under `damage`.
- No speech: write the plan by hand, timed to the action.
