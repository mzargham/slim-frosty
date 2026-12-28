# Optional: perform the whole collection again, 18 designs x 20 performances, with the notebook's own cells.
# Results go to /retrained/experiments.json. If /retrained holds retrained models, those perform.
import contextlib
import io
import json
import os
import subprocess
import sys

PARTS = [(study, pull) for study in ("short", "medium", "long") for pull in (20, 100)]

if len(sys.argv) == 1:
    # one process per part, side by side
    running = [subprocess.Popen([sys.executable, __file__, study, str(pull)]) for study, pull in PARTS]
    if any([process.wait() for process in running]):
        sys.exit("a part of the battery failed")
    results = []
    for study, pull in PARTS:
        name = "/retrained/part_%s_%s.json" % (study, pull)
        results += json.load(open(name, encoding="utf-8"))
        os.remove(name)
    with open("/retrained/experiments.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    sys.exit()

study, pull = sys.argv[1], int(sys.argv[2])
cells = [c for c in json.load(open("slim-frosty.ipynb", encoding="utf-8"))["cells"] if c["cell_type"] == "code"]
sources = ["".join(c["source"]) for c in cells]
setup = sources[:[i for i, s in enumerate(sources) if "configs = {" in s][0] + 1]


def quietly(code, scope):
    with contextlib.redirect_stdout(io.StringIO()):
        exec(code, scope)


import tensorflow as tf
from keras import backend

backend.set_session(tf.Session(config=tf.ConfigProto(intra_op_parallelism_threads=1, inter_op_parallelism_threads=1)))
scope = {}
for source in setup:
    if "def load_model(" in source and os.path.exists("/retrained/master_model.h5"):
        os.chdir("/retrained")
    quietly(source, scope)

from cadCAD.engine import ExecutionContext, ExecutionMode, Executor

results = []
for design in [d for d in scope["designs"] if d[0] == study and d[2] == pull]:
    performances = []
    for performance in range(20):
        scope["np"].random.seed(2026 + performance)
        with contextlib.redirect_stdout(io.StringIO()):
            executor = Executor(ExecutionContext(ExecutionMode().single_proc), [scope["configs"][design]])
            states, _ = executor.execute()
        turns, transcript = [], states[0]["transcript"]
        for state in states:
            if state["transcript"] != transcript:
                mic, before = state["mic"], turns[-1]["mic"] if turns else ""
                turns.append({"mic": mic, "picked": state["carried"][mic] if mic != before else [],
                              "text": scope["split_last_stanza"](state["transcript"])[1]})
                transcript = state["transcript"]
        performances.append(turns)
    results.append({"study": study, "temperature": design[1], "pull": pull, "performances": performances})
    print("%s study, temperature %s, pull %s: done" % design, flush=True)
with open("/retrained/part_%s_%s.json" % (study, pull), "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False)
