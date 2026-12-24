"""Contest entry: copy card.png from the script's directory to /output/entry.png."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "card.png")
OUT_DIR = "/output"
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copy2(SRC, DST)
print(os.path.getsize(DST))
