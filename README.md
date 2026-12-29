# slim-frosty

*A cadCAD model whose state is a text: Robert Frost and Eminem, as two small language models, trade stanzas*
**[@mzargham](https://github.com/mzargham), with Andrew Clark ([@aclarkData](https://github.com/aclarkData)). 2019. Recovered, restored and re-enacted 2026.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25734650.svg)](https://doi.org/10.5281/zenodo.25734650)

> This is a museum exhibit. It is complete, sealed and not maintained. Please look, run it, and leave it as you found it.

## About the work

@mzargham made this as a fun side project in May 2019. It was not about generative AI, which was not yet a thing people
talked about. It was about [cadCAD](https://github.com/cadCAD-org/cadCAD), a tool for simulating complex systems: what
happens to its models and workflows when the state is a text instead of numbers?

The state here is a rap. One model learned from Robert Frost's poems, another from Eminem's lyrics, and a third, the
game master, from both. They all get the same short scenario: one sentence of topic and three rules. From the opening
line *"Double down divergent road rap"*, every turn goes like this:

1. **Cue.** The game master picks a few words from the last stanza for a new poet to carry over.
2. **Write.** Each poet drafts a stanza, and ends it when it judges the stanza finished.
3. **Judge.** Both poets score both drafts. The game master checks what was carried over.
4. **Pass the mic.** The draft the poets like best joins the rap, if the rules allow it.

The poets' opinions decide, and cadCAD limits their autonomy: only whole stanzas, no more than two in a row, and nobody
takes the mic without picking up something from the stanza before. The game master only matters when the mic changes
hands. A poet who keeps it carries on alone.

These are not GPTs. They are LSTM networks that see about 20 words back. Each poet knows about 2,250 words.

The working notebook and its trained models were lost in 2020, when the computer they lived on died.

## The collection

Modeling with cadCAD means running many versions, scoring them and tuning the scores until they say what you mean. So
the exhibit is a collection: 18 designs, each performed 20 times.

| Design choice | Options |
| --- | --- |
| How long the poets studied | short, medium, long |
| How boldly they pick words (temperature) | 0.2, 0.35, 0.5 |
| How strongly they lean toward the cue (pull) | 20, 100 |

The notebook scores all 360 performances. A design fails if it leaves turns empty, recites too much of the original
texts, or gets stuck on a line. Some recitation and repetition is welcome: this is poetry and rap. Four designs passed,
and @mzargham kept two of them.

| | Design B | Design D |
| --- | --- | --- |
| Study, temperature, pull | long, 0.5, 100 | short, 0.35, 100 |
| Neighboring word pairs found in the poet's own text | 68% | 69% |
| Longest run of words copied from the text | 32 words | 12 words |

B's 32 words are the whole chorus of "The Real Slim Shady". D reaches for the same chorus and garbles it.

Both performances below are from the collection. They contain explicit language.

<details>
<summary><b>Design B</b>, performance 15</summary>

```text
Double down divergent road rap

[Frosty]  picks up: home
home the slumbering village always were with
i never talk to hens at life too much
if they should come back from it in the cellar

[Frosty]
son the door and headboard of the cellar in spring
and a spell that we can been day to hear
to tell you what you see in the timber
we know our name i know
books ought to be mad
you can call you see you do
to see me if i don't be enough to be on
you think a man i know

[Slim]  picks up: call
i'm on a football
take to rill a call of shit was i want to witness it to
to be just jottin'
and me fucked just stay true to take up to be me

[Slim]
the way you can just like a thousand dollars are i'm eat was he's
and think this did
and i bad up and not so bad

[Frosty]  picks up: thousand
right let you see in all the furniture
i are that on the world and related to know
it's harmless mother hears it on the door
the early mormons made a thousand horse
as i was what you see in the tail of the sun
and picking you the chance to lave the bedroom
to know to get to them

[Slim]  picks up: right
i don't do speed
don't think i say you think i do right the
i do been sent
but i don't like a fifth
don't just hear a tit
psyche i joke a ring don't i don't never seen a ass like that
i give it to pick my gun of bed at this

[Slim]
i don't could seen a butt like each others shoes to be a father
and you hit a thousand dollars are you eat
i don't got you
i don't speak i have no pee go
and don't get to be me

[Frosty]  picks up: seen
i don't see why i seen him settled whose i be
but that isn't going to let him mind me
i let you be some place from there
and i must do what he got what the truth
you have been to bear of
```

</details>

<details>
<summary><b>Design D</b>, performance 6</summary>

```text
Double down divergent road rap

[Frosty]  picks up: road
and near the road off the sun
and far out on the cellar ones a house
and often seen it sailing there years
to come out i had a glimpse house out in such the cellar house
and such a gentle lot and such a gentle cast
and suddenly a lake to such a stray

[Frosty]
the height of the sun
and stroked it as the tail of the cellar

[Slim]  picks up: hard
and i ain't hard that the world
i think my shit on the trunk
i won't shady down oh no
i won't the real slim shady and do so fuck you like the world
i think the real shady
please stand up please stand up
please stand up please stand up
'coz i slim shady up up

[Slim]
'coz i know you like your keys
and go back up
and i know the real shady
i slim shady up up up
all i slim shady yes you don't know you like to get
i don't know you fit the feet

[Frosty]  picks up: feet
i know to get right
and dawn goes still for the feet
mother easy wind and downy flake

[Frosty]
the height of the sun
and kept i could see the tail of of it
and there's the sun door
he won't see the way to do
it's woman cars i were
and dawn adding frost to snow

[Slim]  picks up: kept
i can be just like at all
you be just say you ain't beautiful
and be right to and just kept lip you imitating
just know to be to just like you be like the alarm
you can be all be gray
but a calling to follow to the closest restroom

[Slim]
i just wanna grow up and like you like the seat
i treat to be a valium clear in me for the door
i do you ain't even like
then you calling to talk like your girlfriend
```

</details>

## Where it was found

On an orphaned branch of the cadCAD tutorials:
[`cadCAD-Tutorials`, branch `slim-frosty`](https://github.com/cadCAD-org/cadCAD-Tutorials/tree/slim-frosty/02%20Reference%20Models/slim-frosty).

| Date | What happened |
| --- | --- |
| 14 May 2019 | @mzargham commits the [scaffold](https://github.com/cadCAD-org/cadCAD-Tutorials/commit/3a83942043e5e464662aafdbde7260e93a1a7199) |
| 15 May 2019 | It is [removed](https://github.com/cadCAD-org/cadCAD-Tutorials/commit/7e43b4fcb07a6f1a092db2190c03453ba70b3701) from the main tutorials |
| June to September 2019 | Andrew Clark ([@aclarkData](https://github.com/aclarkData)) continues it on the branch and adds [trained models](https://github.com/cadCAD-org/cadCAD-Tutorials/commit/28cec981d7fb13de05aa2bd8e59fda50b75de064) |
| 2020 | The computer holding the working version dies |
| December 2026 | Recovered, restored and re-enacted |

The branch held an unfinished version: the notebook stopped with an error, the scoring was a placeholder, one saved
model was untrained and the other answered "the" to everything.

### The training texts

The texts are not in this repository. Both come from the first commit of the original,
[`3a83942`](https://github.com/cadCAD-org/cadCAD-Tutorials/tree/3a83942043e5e464662aafdbde7260e93a1a7199/02%20Reference%20Models/slim-frosty).
That commit does not say where they were collected. Building the image fetches them by content hash, from
[Software Heritage](https://www.softwareheritage.org/) first, then from IPFS, and from that commit only if both fail.
It stops if a hash does not match.

| Text | SHA-256 |
| --- | --- |
| `robert_frost.txt`, all of it used | `ded0565d097c2b5632cf25a0b21b2ad21e60c96a01be65940d09568db82402ec` |
| `slim_shady.txt`, the whole file | `fb54fd29fe1ce103c4592fe3a9e50752914c9c2ea33121cec46fcac627f40d38` |
| `slim_shady.txt`, the 1,581 lines used, without the last line break | `00a4206f7bdf54f8db70c718a1b08f423ef21ef2f269c797611ff7b25ae1aec0` |

| Text | IPFS address (CID) |
| --- | --- |
| `robert_frost.txt` | `bafkreig62blf2cl4fnldftzfuczbwkwsdzqms2qbxzszidijk2g3qjac5q` |
| `slim_shady.txt` | `bafybeidsbrxdpkuvgj4fg6y6eiuw4wcim7jt7rrvvf3fpbonqavo6in4l4` |

### The license

[GPL-3.0](LICENSE), inherited by choice from
[cadCAD-Tutorials](https://github.com/cadCAD-org/cadCAD-Tutorials/blob/3a83942043e5e464662aafdbde7260e93a1a7199/LICENSE),
where this was recovered from. It does not cover the poems and lyrics, or the lines from them that the performances
recite.

## Restored and re-enacted

Done in December 2026. The artifacts were restored. Then their use was re-enacted.

### The machine part: restored

Repaired by @mzargham using Claude Code.

| Artifact | What was done |
| --- | --- |
| Concept, opening line, texts | original |
| Model design: word embedding, two LSTM layers, softmax | original |
| Code connecting the pieces | original, bugs fixed |
| Scoring of the drafts | rebuilt from the notes left in the placeholders |
| Both poets' models | retrained, to three levels of study |
| The game master's model | rebuilt from @mzargham's memory |
| Training | now practices on every word it reads, and ignores blank padding |
| Training text | line and stanza breaks added as words, so the models learn when to stop |
| Slim's text | first 1,581 lines of the lyrics file, to match Frosty |
| Stray quotation marks | suppressed: Frosty had learned them as a word |
| Software versions | Keras 2.1.6 is recorded in the 2019 files; the rest are matched to the period |

### The human part: re-enacted

@mzargham, the architect of [cadCAD](https://github.com/cadCAD-org/cadCAD) (see its repository for full attributions),
worked with the restored models the way cadCAD models were built, tested and validated in 2019: state the rules, run the
model, read what comes out, adjust, run again. The pattern is drawn in the
[methodology folder](https://github.com/cadCAD-org/cadCAD-Tutorials/tree/master/03%20Methodology) of the repository
where this was found.

- **The rules** come from @mzargham's memory. The surviving branch only hints at them.
- **The mechanisms** changed as @mzargham read performances. The process for calibrating the dynamic game by adjusting the policies and mechanisms matches cadCAD best practices later documented in [this series](https://blog.block.science/complex-systems-modeling-maids-gds-cadcad/).
- **The scores** were tuned twice, first to catch designs that get stuck, then to stop punishing ordinary refrains.
- **The numbers** (the limits, the options and the pass marks) were set based on the reruns in 2026.

## What came after

@mzargham traces a later idea back to this model: treating a language model as a system whose state is text, steered by
feedback on meaning. See
[Semantic State Feedback](https://github.com/DynamicalSystemsGroup/ssfb-eval-demo/blob/main/docs/semantic_state_feedback_policy.md).

Related repositories from the years between:

- [Profbot](https://github.com/mzargham/profbot) (2023): language models sit an exam, and another model grades it.
- [RolePlayer](https://github.com/mzargham/RolePlayer) (2023): a storytelling game for text-based agents, sketched as a
  dynamic game.
- [Prompt crawling](https://github.com/DynamicalSystemsGroup/prompt-crawling-poc) (May 2024, restored and
  re-enacted December 2026): the state is a graph, and a language model is the local update rule. Starting from one
  video game, *Elden Ring*, the graph grows itself.
  [doi:10.5281/zenodo.25734782](https://doi.org/10.5281/zenodo.25734782)
- [Omnipedia demo](https://github.com/mzargham/wiki-demo) (July 2024), with [@metasj](https://github.com/metasj):
  language models draft wiki articles on frontier knowledge, then check them against Wikipedia's style guides before
  people review them. It led directly to [Wikius Omnipedia](https://github.com/wikius/omnipedia).

Related papers:

- M. Zargham and J. Shorish, "Generalized Dynamical Systems Part I: Foundations", WU Vienna working paper, 2022.
  [doi:10.57938/e8d456ea-d975-4111-ac41-052ce73cb0cc](https://doi.org/10.57938/e8d456ea-d975-4111-ac41-052ce73cb0cc)
- M. Zargham, "Formalizing Document Assurance: A Topological Framework for Verification, Validation, and Human
  Accountability", *INCOSE International Symposium* 36(1), 1501–1514, 2026.
  [doi:10.1002/iis2.70203](https://doi.org/10.1002/iis2.70203)
- J. K. Hollek, M. Zargham and M. Kumar, "Ontology-Based Contextual AI Evaluations (OB-CAIE) Methodology", preprint, 2026.
  [arXiv:2610.00529](https://arxiv.org/abs/2610.00529)

## Quickstart

You need [Docker](https://docs.docker.com/get-docker/). Building the image needs an internet connection. Running it does not.

```bash
git clone https://github.com/mzargham/slim-frosty.git
```

```bash
cd slim-frosty
```

```bash
docker build -t slim-frosty .
```

```bash
docker run --rm -p 127.0.0.1:8888:8888 slim-frosty
```

Open <http://localhost:8888/notebooks/slim-frosty.ipynb?token=slimfrosty>. The notebook opens with the scored
collection and a saved performance of each kept design.

The image is built for x86_64 processors. It has not been tested on Apple Silicon.

## Run a new performance

In the notebook, choose **Kernel > Restart & Run All**. It takes about a minute. It scores the collection again, then B
and D each give a new performance, printed at the end. Each run is different, because the poets draw their words at
random, favoring the likely ones. Now and then a performance runs short: if no poet can answer the cue, nobody gets the
mic that turn.

To hear any of the other 16 designs, add it to `shortlist` in the notebook.

Nothing you change is kept. Press Ctrl+C in the terminal to close the exhibit, and the next visit starts fresh.

## Optional: retrain the models

Not needed to run the exhibit. This repeats the training of all three models from scratch (about 40 minutes on 6 processor cores), copies the new
models into a `retrained` folder, and leaves the exhibit's own models alone. Training is random, so the new models will
differ.

```bash
docker run --name slim-frosty-retrain slim-frosty python retrain.py
```

```bash
docker cp slim-frosty-retrain:/retrained .
```

```bash
docker rm slim-frosty-retrain
```

## Optional: perform the collection again

This repeats all 360 performances with the exhibit's own models (about 10 minutes on 6 processor cores). The random seeds are fixed, so the
new `experiments.json` should match the exhibit's.

```bash
docker run --name slim-frosty-battery slim-frosty python battery.py
```

```bash
docker cp slim-frosty-battery:/retrained/experiments.json .
```

```bash
docker rm slim-frosty-battery
```
