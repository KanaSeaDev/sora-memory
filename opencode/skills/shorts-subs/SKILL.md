---
name: shorts-subs
description: Indonesian meme subs for KanaSea Shorts. Offline auto-caption with faster-whisper, karaoke ASS burn, saweria CTA, synth SFX. Use when subs, subtitle, caption, Shorts_Out, bakar subs, meme subs, karaoke, auto caption, saweria, sound effect, Batch9, vertical video.
---

# ShortsSubs

Offline Indonesian subtitle pipeline for KanaSea vertical Shorts. No YouTube
upload needed. Verified 2026-10-11 on i7-3770K / 8GB RAM / GTX 1050 Ti.

## Locked standard (do not regress)

- Dialogue subs bottom-center, karaoke white-to-yellow word sweep,
  entry overshoot pop (scale past 100 then settle).
- Saweria CTA text at the very top, level with the chibi ava,
  never merged with dialogue subs (v1 CTA covered dialogue).
- Top-center dialogue is banned, it covers the player avatars.
- Zoom punch and center impact flashes were tried and rejected as too much.
- SFX on hype moments with voice auto-ducking (v5 = v3 visuals + sound).

## Pipeline

```
clip.mp4
  |-- [Transcribe] faster-whisper small, language id -> words.json
  |-- [Fix] Kana corrects misheard lines (verbatim spoken Indonesian)
  |-- [Build] words.json + fixes -> meme.ass (karaoke + pop + CTA top)
  |-- [Burn] ffmpeg libass -> *_subsID*.mp4 (video re-encode, CRF 20)
  |-- [SFX] synth boom/whoosh/ding -> mix with sidechain duck -> final
```

Python lives at `C:\Users\ini nama\AppData\Local\Programs\Python\Python312\python.exe`
(the shell PATH often does not know `python`, always use the full path).

### 1. Transcribe

```powershell
& "C:\Users\ini nama\AppData\Local\Programs\Python\Python312\python.exe" "<SKILLDIR>/Tools/transcribe.py" "<clip.mp4>" "<words.json>"
```

Output: `{language, segments: [{start, end, text, words: [{w, start, end}]}]}`.

### 2. Build ASS

```powershell
& "C:\Users\ini nama\AppData\Local\Programs\Python\Python312\python.exe" "<SKILLDIR>/Tools/build_ass.py" "<words.json>" "<meme.ass>" --fix "1=cuma gw mau bikin ini anjir" --impact "3=100!"
```

Repeat `--fix IDX=text` per corrected segment, `--impact IDX=WORD!`
per hype flash. Base styles live in `D:\Shorts_Out\subs_template_meme.ass`.

Styles: Meme 56 / Hype 62 (Arial bold, white base, yellow karaoke
sweep, black stroke, bottom-center MarginV 180), Hook 64 top 2s,
CTA 44 green top, Impact 96 center flash 0.55s.

### 3. Burn

```powershell
ffmpeg -hide_banner -y -i "<clip.mp4>" -vf "ass='<D\:/path/meme.ass>':fontsdir='C\:/Windows/Fonts'" -c:v libx264 -preset veryfast -crf 20 -c:a copy "<clip_subsID.mp4>"
```

ASS files must be written UTF-8 with BOM or libass mangles Indonesian text.

### 4. SFX mix

Synth (mono 48kHz, all offline with lavfi aevalsrc):

```powershell
ffmpeg -hide_banner -y -v error -f lavfi -i "aevalsrc=sin(2*PI*55*t)*exp(-7*t)+0.6*sin(2*PI*82.5*t)*exp(-9*t):s=48000:d=0.7" -c:a pcm_s16le boom.wav
ffmpeg -hide_banner -y -v error -f lavfi -i "aevalsrc=sin(2*PI*(300+2400*t*t)*t)*exp(-3*t)*(1-exp(-20*t)):s=48000:d=0.5" -c:a pcm_s16le whoosh.wav
ffmpeg -hide_banner -y -v error -f lavfi -i "aevalsrc=sin(2*PI*1318*t)*exp(-9*t)+0.5*sin(2*PI*1976*t)*exp(-12*t):s=48000:d=0.5" -c:a pcm_s16le ding.wav
```

Mix with delays in ms (`adelay=MS|MS` after `aformat=channel_layouts=stereo`),
duck the voice under hits with sidechaincompress, then amix:

```powershell
ffmpeg -hide_banner -y -v error -i "<subsID.mp4>" -i boom.wav -i whoosh.wav -i ding.wav -filter_complex "[1:a]aformat=channel_layouts=stereo,adelay=11000|11000,volume=0.5[b1];[3:a]aformat=channel_layouts=stereo,adelay=19360|19360,volume=0.4[d1];[b1][d1]amix=inputs=2:normalize=0[sfx];[0:a][sfx]sidechaincompress=threshold=0.05:ratio=8:attack=10:release=300:makeup=1[duck];[duck][sfx]amix=inputs=2:normalize=0[aout]" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 128k "<final.mp4>"
```

Verify placement by rendering the `[sfx]` bus alone and checking
volumedetect: loud on hit windows, -91 dB in gaps.

## Gotchas

- `av` must be 14.2.0. v19 breaks faster-whisper audio decode
  (`open() got an unexpected keyword argument 'metadata_errors'`).
- FFmpeg `whisper` filter crashes with illegal instruction on this PC.
  Never use it.
- Vosk has no official Indonesian model. Never promise it.
- ffmpeg expr has no `and`/`or`/`between` in this build. Use boolean
  multiply: `gte(t\,11)*lte(t\,11.5)`. Escape commas with backslash
  even inside quotes.
- KanaSea Shorts source of truth: `D:\Shorts_Out\STATUS.txt`
  (tracker) and `upload_pack.txt` (titles, tags, captions).
- Models cache lives on D: (`D:\Shorts_Out\models\cache`), keep C: above 35GB free.
- Per-batch work files go in `<Batch>/subs_auto/` (words JSON, ASS, WAVs).
- Output naming: `<clip>_subsID.mp4`, revisions `_subsIDv2`, `_subsIDv3`...

## File map

- `D:\Shorts_Out\subs_template_meme.ass` ... locked style template
- `D:\Shorts_Out\models\cache` ... faster-whisper small model
- `D:\Shorts_Out\STATUS.txt` ... batch tracker, layout rules noted under TOOLS
