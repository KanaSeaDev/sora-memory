# Transcribe a clip to Indonesian word-level JSON with faster-whisper.
# Usage: python transcribe.py <clip.mp4> <words.json>
import json
import sys

from faster_whisper import WhisperModel

VIDEO = sys.argv[1]
OUT = sys.argv[2]

model = WhisperModel("small", device="cpu", compute_type="int8",
                     download_root=r"D:\Shorts_Out\models\cache")
segments, info = model.transcribe(VIDEO, language="id", beam_size=5,
                                  word_timestamps=True)
rows = []
for s in segments:
    words = [{"w": w.word.strip(), "start": round(w.start, 2),
              "end": round(w.end, 2)} for w in (s.words or [])
             if w.word.strip()]
    rows.append({"start": round(s.start, 2), "end": round(s.end, 2),
                 "text": s.text.strip(), "words": words})
print("LANG:", info.language, "PROB:", round(info.language_probability, 2),
      "SEGMENTS:", len(rows),
      "WORDS:", sum(len(r["words"]) for r in rows))
with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"language": info.language, "segments": rows}, f,
              ensure_ascii=False, indent=1)
print("WROTE:", OUT)
