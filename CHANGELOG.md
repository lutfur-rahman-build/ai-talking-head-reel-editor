# Changelog

## Preview + homepage refresh — 2026-12-31
- New flagship preview: 60s product selling reel (hook, fabric proof,
  580 taka price tag, colour grid, ORDER NOW) — highlight GIF, cover,
  8-frame proof sheet and compressed full MP4 in `preview/`.
- README home page redesigned preview-first: three demo reels up top,
  proof sheet, feature table, collapsible FAQ, clearer quickstart.

## Final FREE edition — 2026-12-29 (Kinetic Gold only)
- One style only: Kinetic Gold (`--style kinetic --accent gold`),
  gold gradient hero text, Baloo Da 2 Bangla hero font.
- Physically stripped: all other style code, music, fonts and
  background scenes removed from the pack; the engine now rejects
  any style except kinetic.
- B-roll rule: agent asks for user assets first; if none, it
  generates a caption-matching image with slow zoom/pan motion.
  Graphic beats are never flat text-only — full background/crop
  image behind the text, or icon/product image between text lines.
- No glassmorphism labels over captions.
- Licence: free for personal content; copy-to-sell / resell /
  repackage / re-upload prohibited, with an explicit AI-agent rule.
  Third-party licence texts live in `licenses/`.
- Output: 1080x1920 MP4, loudness -14 LUFS.
- Slim audit: removed 12 never-picked library sounds, 5 props the
  director never selects, the example plan and a duplicate engine
  README; built-in SFX and music beds converted wav/flac -> ogg.
  Every remaining folder is used by the Kinetic Gold render path.
