# Kinetic Gold — the one free style

This pack contains exactly one style. `--style kinetic --accent gold`
is the only accepted combination; anything else is rejected.

## Theme preset
```json
"theme": {"accent": "gold", "mode": "dark",
  "hi": "#FFE98A", "lo": "#E8930C",
  "fhi": "#FFF6C4", "flo": "#FFB300",
  "bg1": "#201204", "bg2": "#3A2005", "bg3": "#0E0701",
  "band": "#2A1803"}
```
Hero font: Baloo Da 2 ExtraBold (bundled default). Latin/UI: Inter.

## Scenes you can use
`talk` (speaker, captions, optional text behind head), `photo`
(full-screen B-roll image/clip with slow zoom/pan), `props`
(icon/product image between text lines), `grid` (four options +
verdict), `map` (country routes), `phone` (social feed), `cta`
(post card + second option), `blueprint` (line drawing to real),
`plain` (graphic background — only with an image behind the text or
a prop between the lines; never flat text-only).

## B-roll rule
Ask for user assets first. If none, generate a caption-matching image
(no text/logo in it) and add motion (`zoom: [1.12, 1.02]`). Graphic
beats always carry an image behind or between the text. No
glassmorphism labels over captions.

## Transitions and sound
Transitions: `orb`, `leak`, `slide`, `zoom`, `flash`, `cut`.
Music beds: bundled `soft`/`drive`, ducked under voice, -14 LUFS.
Sound effects are auto-picked from the bundled library.

See `director.md` for when to use what and `plan-format.md` for fields.
