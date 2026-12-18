import sys, importlib, json
sys.path.insert(0, "/workspace/build")
import tts, render

mod = importlib.import_module(sys.argv[1])
spec = mod.PAGE
items = render.collect_audio_texts(spec)
print("segments:", [(k, len(t)) for k, t in items])
audio = tts.get_many(items)
path, size = render.page(spec, audio)
print("wrote", path, size)
