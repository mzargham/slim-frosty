# Optional: retrain all three models with the notebook's own training cells.
# Results go to /retrained; the models in the exhibit are never changed.
import json
import os
import subprocess
import sys

NAMES = ["slim", "frosty", "master"]

if len(sys.argv) == 1:
    # one process per model, side by side
    running = [subprocess.Popen([sys.executable, __file__, name]) for name in NAMES]
    sys.exit(max([abs(process.wait()) for process in running]))

cells = ["".join(c["source"]) for c in json.load(open("slim-frosty.ipynb", encoding="utf-8"))["cells"]]


def cell(text):
    found = [c for c in cells if text in c]
    assert len(found) == 1, text
    return found[0]


import tensorflow as tf
from keras import backend

threads = max(1, os.cpu_count() // len(NAMES))  # share the processor fairly
backend.set_session(tf.Session(config=tf.ConfigProto(intra_op_parallelism_threads=threads, inter_op_parallelism_threads=1)))
scope = {}
for text in ["import tensorflow as tf", "slim_data = open(", "def dataset_preparation(",
             "slim_total_words = vocabulary(", "def create_model("]:
    exec(cell(text), scope)
os.makedirs("/retrained", exist_ok=True)
os.chdir("/retrained")
exec(cell("train(%s_data," % sys.argv[1]), scope)
