# Publish Guide — Reel Expert Skills FREE (GitHub)

Link first, step by step. Ekta note agei: **Muse theke GitHub push 403
fail kore**, tai upload-ta apnakei korte hobe — niche prottek step direct
deya ache, copy-paste text shoho.

## Step 1 — Notun repo banan

Link: https://github.com/new

- **Repository name:** `reel-expert-skills-free`
- **Description:** niche Step 2-er text-ta copy-paste korun
- **Public** select korun
- "Add a README file", ".gitignore", "license" — **ektao tick diben na**
  (pack-er vitorei README, .gitignore ar LICENSE ache; tick dile upload-e
  conflict hobe)
- **Create repository** click korun

## Step 2 — Description (copy-paste)

Repo bananor somoy, ba pore repo page-e **About** section-er gear icon
(⚙) click kore Description box-e eta paste korun:

```text
FREE AI reel editor skill for Claude Code & AI agents: talking-head video to premium vertical reel with Bangla captions (Baloo Da 2), kinetic hero text, text behind speaker and B-roll. One style: Kinetic Gold.
```

About section-e **Website** khali rakhleo cholbe. "Use your GitHub Pages
website" tick deyar dorkar nai.

## Step 3 — Topics (copy-paste)

About section-er gear icon-e **Topics** box-e ekta ekta kore (ba space
diye alada kore) egulo boshan:

```text
ai-reel-editor claude-code-skill ai-agent-skill video-editing bangla-captions kinetic-captions talking-head-video text-behind-speaker b-roll vertical-video reels shorts bangla free-video-editing
```

(`topics.txt` file-eo same list line by line ache.)

## Step 4 — File upload korun

**Option A — Browser diye (easy):**

1. Khali repo page-e **"uploading an existing file"** link-e click korun
   (ba repo URL-er sheshe `/upload/main` jog korun:
   `https://github.com/lutfur-rahman-build/reel-expert-skills-free/upload/main`)
2. Zip file-ta age unzip korun, tarpor **zip-er vitore thaka sob file ar
   folder** (README.md, SKILL.md, engine/, docs/, licenses/, assets/,
   preview/, LICENSE, .gitignore shoho) drag kore upload box-e chere din.
   **Zip file-ta nije upload korben na** — vitore contents upload hobe.
3. Niche **Commit changes** click korun.

Note: GitHub browser upload-e ekbare 100 file-er beshi / boro file atke
jete pare. Atke gele Option B use korun.

**Option B — Git command diye (PC-te Git thakle):**

Unzip kora folder-er vitore terminal khule:

```bash
git init
git add .
git commit -m "Reel Expert Skills FREE v1.0.0 — Kinetic Gold"
git branch -M main
git remote add origin https://github.com/lutfur-rahman-build/reel-expert-skills-free.git
git push -u origin main
```

`.gitignore` age thekei `job/` folder ar `preview/*.mp4` bad diye rakhbe,
tai boro MP4 git-e uthbe na — preview GIF ar cover uthbe.

## Step 5 — Social preview image set korun

1. Repo page-e **Settings** tab-e jan
2. Niche scroll kore **Social preview** section khujun
3. **Edit** → **Upload an image** click kore pack-er
   `assets/banner.png` file-ta select korun
4. Save hoye gele Facebook/WhatsApp/X-e repo link share korle ei
   banner-tai dekhabe

## Step 6 — Release v1.0.0 banan

Link: `https://github.com/lutfur-rahman-build/reel-expert-skills-free/releases/new`

- **Choose a tag:** `v1.0.0` likhe **Create new tag: v1.0.0 on publish**
  select korun
- **Release title:** `Reel Expert Skills FREE v1.0.0 — Kinetic Gold`
- **Describe this release:** niche text-ta copy-paste korun
- Chaile zip file-ta **Attach binaries** box-e drag kore din (download
  shohoj hobe)
- **Publish release** click korun

Release notes (copy-paste):

```markdown
## Reel Expert Skills — FREE v1.0.0 (Kinetic Gold)

A free AI reel editor skill for Claude Code & AI agents. Give it a
talking-head video, approve the preview stills, and collect a finished
1080x1920 vertical reel: word-timed Bangla captions (Baloo Da 2), gold
kinetic hero text, text behind the speaker, B-roll with motion, 3D
props, maps, SFX and music ducking.

### What's inside
- One style only: **Kinetic Gold**
- B-roll rule built in: the agent asks for your assets first; if you
  have none, it generates a caption-matching image with motion. Graphic
  beats are never flat text-only.
- Windows + Mac setup guides, Bangla quick start (START-HERE-BN.md)
- Demo reels and preview GIFs in the `preview/` folder

### Quickstart
1. Download and unzip (keep the folder structure).
2. Open Claude Code / Claude app with code execution / another agent
   that can run shell commands and view images.
3. Say: "Read `SKILL.md` in this folder and follow it. Here is my
   video: `my-video.mp4`"

### Licence
Free for personal content creation (your own and client videos).
Videos you create are yours. Do not copy, sell, resell, repackage or
re-upload this pack — send people to this repo instead. See LICENSE.
```

## Step 7 — Preview folder note

- `preview/` folder-e demo GIF (`bangla-preview.gif`,
  `english-preview.gif`) ar cover image git-e uthbe — README-te eguloi
  dekhabe.
- Full demo MP4 (`bangla-full-reel.mp4`, `english-15s-reel.mp4`)
  `.gitignore`-e bad deya ache, tai git-e uthbe na. Manushke full video
  dekhate chaile release-er **Attach binaries**-e MP4 duto alada kore
  drag kore din, ba Facebook post-e video diye repo link pin kore din.
- README-te MP4 link duto `preview/` path-ei deya ache; MP4 git-e na
  uthle GitHub-e oi link click korle file pawa jabe na — tai release-e
  attach kora tai best.

## Step 8 — Pin / share

- Nijer GitHub profile-e giye **Customize your pins** theke
  `reel-expert-skills-free` repo-ta pin korun.
- Facebook post-e repo link din; social preview banner auto dekhabe.

## Checklist (publish-er age ekbar dekhe nin)

- [ ] Repo name: `reel-expert-skills-free`, Public
- [ ] Description + topics bosano (Step 2–3)
- [ ] Contents upload hoyeche, zip file na (Step 4)
- [ ] Social preview: `assets/banner.png` (Step 5)
- [ ] Release `v1.0.0` publish, notes paste kora (Step 6)
- [ ] README khule banner + preview GIF dekhacche kina check
