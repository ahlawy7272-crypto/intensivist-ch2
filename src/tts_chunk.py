import sys, importlib
sys.path.insert(0, "/workspace/build")
import tts, render
mod = importlib.import_module(sys.argv[1])
a, b = int(sys.argv[2]), int(sys.argv[3])
items = render.collect_audio_texts(mod.PAGE)
print("total segments", len(items))
for i, (k, t) in enumerate(items):
    if a <= i < b:
        tts.get(t) if False else None
sub = items[a:b]
print("doing", a, b, [k for k, _ in sub])
tts.get_many(sub)
print("chunk done", a, b)
