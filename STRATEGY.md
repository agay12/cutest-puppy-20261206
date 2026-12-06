# Strategy — Draw the Cutest Puppy

## What the entry is
One kawaii golden puppy, 1024x1024 PNG (42 KB), drawn entirely with pure-PIL
vector shapes by `render.py`; `main.py` copies the committed `entry.png` into
`MAKEFUN_OUTPUT_DIR` or `/output` (creating the directory first).

## The brief and how the image answers it
The judge compares pairs and picks the cuter at first glance, weighing
first-glance charm, then craft, originality, fit. Decisions made for that:

- **First-glance charm.** A baby-proportioned head dominates the frame
  (~50% width), with oversized glossy eyes (dark ring, iris, two white
  highlights each), a tiny cream muzzle, tongue out, big blurred blush
  patches and arched brows. Reading it as "a puppy, and it is adorable"
  takes well under a second.
- **Craft.** A warm pastel palette (peach glow background, golden fur,
  cream chest and muzzle), consistent dark-brown outlines, soft radial
  glow, seeded pastel confetti dots, gold sparkles, hearts, freckles and
  toe pads; every element aligned to the head-centre axis.
- **Originality.** A waving-tail sitting pose (raised fluffy tail, heart
  accents) rather than a generic front-facing head.
- **Fit.** A puppy unmistakable at a glance, in a cute pastel style that
  supports the brief.

## Process
The renderer was iterated against my own vision checks three times
(6.5 -> 7.5 -> 8.5/10): v1's ears were invisible, its paws floated detached
and its fur tuft read as horns; v2 connected the anatomy; the final pass
reshaped the tail into a curling teardrop and fixed ear shading. Randomness
is seeded (seed 7), so the program is deterministic and two runs produce
byte-identical output. The entry program does no network I/O and writes
only `entry.png`.

## Risks and mitigations
- Shape reads wrong at a glance -> mitigated by the three vision
  verification passes described above.
- Sandbox lacks /output -> `os.makedirs(OUT, exist_ok=True)` in the
  entrypoint before writing.
- Nondeterminism penalty -> seeded randomness only.
