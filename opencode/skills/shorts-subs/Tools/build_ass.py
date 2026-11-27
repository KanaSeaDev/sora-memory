# Build locked-standard meme ASS from a words JSON file.
# Usage: python build_ass.py <words.json> <meme.ass>
#        [--fix IDX=text]... [--impact IDX=WORD!]... [--hook TEXT]
# Segment indexes are zero-based in transcript order. Corrected segments get
# synthesized word timings weighted by character length.
import argparse
import json

HOOK_DEFAULT = "LIVE MALAH HEBOH?"
HYPE_DEFAULT = set()


def parse_kv(pairs):
    out = {}
    for p in pairs:
        idx, _, text = p.partition("=")
        out[int(idx)] = text
    return out


def ts(sec):
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def synth_words(text, start, end):
    parts = text.split()
    weights = [max(1, len(p)) for p in parts]
    total = sum(weights)
    dur = max(0.3, end - start)
    t = start
    out = []
    for p, wgt in zip(parts, weights):
        d = dur * wgt / total
        out.append({"w": p, "start": round(t, 2), "end": round(t + d, 2)})
        t += d
    return out


def karaoke(words):
    # Unsung base white, sung highlight yellow (ASS fills Secondary->Primary).
    bits = []
    for w in words:
        cs = max(5, int(round((w["end"] - w["start"]) * 100)))
        bits.append(f"{{\\k{cs}}}{w['w']} ")
    return "".join(bits).rstrip()


HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
ScaledBorderAndShadow: yes
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Meme,Arial,56,&H0000E5FF,&H00FFFFFF,&H80000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,2,2,40,40,180,1
Style: Hype,Arial,62,&H0000E5FF,&H00FFFFFF,&H80000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,40,40,180,1
Style: Hook,Arial,64,&H0000E5FF,&H000019FF,&H80000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,8,40,40,40,1
Style: CTA,Arial,44,&H0000FF00,&H000019FF,&H80000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,2,8,40,40,40,1
Style: Impact,Arial,96,&H0000E5FF,&H00FFFFFF,&H801010B0,&H80000000,-1,0,0,0,100,100,0,0,1,5,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

ap = argparse.ArgumentParser()
ap.add_argument("words_json")
ap.add_argument("out_ass")
ap.add_argument("--fix", action="append", default=[],
                help="IDX=corrected verbatim text, repeatable")
ap.add_argument("--impact", action="append", default=[],
                help="IDX=FLASHWORD!, repeatable (default off, v4 rejected)")
ap.add_argument("--hook", default=HOOK_DEFAULT)
ap.add_argument("--hype", default="",
                help="comma separated hype segment indexes, e.g. 1,2,3,4")
args = ap.parse_args()

fix = parse_kv(args.fix)
impact = parse_kv(args.impact)
hype_idx = set(int(x) for x in args.hype.split(",") if x.strip())
hype_idx |= set(impact)
# Fixed lines are spoken harder, render them big as well.
hype_idx |= set(fix)

with open(args.words_json, encoding="utf-8") as f:
    data = json.load(f)

events = [f"Dialogue: 0,0:00:00.00,0:00:02.00,Hook,,0,0,0,,"
          f"{{\\fad(120,120)\\fs68}}{args.hook}"]
for i, seg in enumerate(data["segments"]):
    text = fix.get(i, seg["text"].strip())
    words = synth_words(text, seg["start"], seg["end"]) if i in fix \
        else seg["words"]
    if not words:
        continue
    style = "Hype" if i in hype_idx else "Meme"
    fx = ("{\\fad(120,120)\\move(360,1080,360,1040,0,220)"
          "\\t(0,120,\\fscx112\\fscy112)\\t(120,260,\\fscx100\\fscy100)}")
    events.append(f"Dialogue: 1,{ts(seg['start'])},{ts(seg['end'])},"
                  f"{style},,0,0,0,,{fx}{karaoke(words)}")
    if i in impact:
        t0 = seg["start"]
        boom = ("{\\fad(80,150)\\t(0,150,\\fscx160\\fscy160\\frz-6)"
                "\\t(150,450,\\fscx100\\fscy100\\frz0)}")
        events.append(f"Dialogue: 2,{ts(t0)},{ts(t0 + 0.55)},Impact,,0,0,0,,"
                      f"{boom}{impact[i]}")
events.append("Dialogue: 0,0:00:24.00,0:00:30.00,CTA,,0,0,0,,"
              "{\\fad(200,200)}SUBSCRIBE KANASEA \\Nsaweria.co/KanaSea")

with open(args.out_ass, "w", encoding="utf-8-sig") as f:
    f.write(HEADER + "\n".join(events) + "\n")
print("EVENTS:", len(events))
print("WROTE:", args.out_ass)
