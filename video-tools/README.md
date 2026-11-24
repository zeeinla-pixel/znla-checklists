# ZNLA video tools

Visual-diary style for ZNLA reels: a voiceover, plus a paper-doll cut-out of you on orange brand stripes.

## 1. Install on your Mac (one time, ~15 min)

Open Terminal and paste these one at a time:

```bash
# Homebrew (skip if you already have it), then ffmpeg + node
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install ffmpeg node

# Reel effects (7 effects: clothesline, light trail, text behind, reel wall, tiny me, reel fan, iphone)
git clone https://github.com/nicolapocock/claude-reel-effects.git ~/claude-reel-effects
bash ~/claude-reel-effects/setup.sh

# Paper doll reel
npx skills add nicolapocock/paper-doll-reel
python3 -m venv ~/.paper-doll-venv
~/.paper-doll-venv/bin/pip install pillow numpy scipy "rembg[cpu]"
```

The first cut-out downloads a ~170 MB model, so it's slow once and fast after that.

## 2. Safety + test check (done 2026-11-24)

- **Code review:** no hidden uploads, no tracking, nothing touches files outside its own folders. Your clips stay on your laptop.
  `setup.sh` only creates `~/.reel-effects-venv` and `~/.claude/skills/reel-effects`.
- **Paper doll:** cut-out, stills and full render all work (11 s reel in about 3 min on a cloud machine; faster on a Mac).
- **Effects:** all 7 render correctly.
- **Needs wifi while rendering:** the effects load an animation library and fonts from the web.
- **Licences:** paper doll is MIT (free). Effects are PolyForm Shield: free for your reels and clients, but don't sell the tool itself.

## 3. ZNLA style frame (`znla_frame.py`)

Makes a 1080x1920 frame with brand stripes (sunset orange `#FD8842` / golden amber `#FC9E41`),
a torn cream paper edge around your cut-out, and pixel text in cream with an espresso shadow.

```bash
~/.paper-doll-venv/bin/python znla_frame.py my-cutout.png out.png "what is|an f1|visa?" --font PixelifySans-Bold.ttf
```

`|` starts a new line. `--side left` puts you on the left and the text on the right.
Font: Pixelify Sans from Google Fonts. See `znla-sample.png` for a sample made with a stand-in photo.

## 4. Visa / USCIS walkthrough idea

The iphone effect plays any clip inside the phone. Screen-record the USCIS site on your phone, then:
"give uscis-recording.mp4 the iphone effect with my wireframe" (draw the wireframe at excalidraw.com).

## Folders to send Claude

- **ZeeinLA Carousel Picture Facial Expressions:** your face bank (Claude can relabel these by emotion)
- **ZNLA photo dumps:** background videos and B-roll
- **Outfit screenshots:** one per look
