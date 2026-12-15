<p align="center">
  <img src="assets/logo.jpg" alt="Where Von Neumann Stopped, A Visit Flips the Cell, Stratum Research Group" width="760" />
</p>

# Where Von Neumann Stopped: A Visit Flips the Cell

Stratum Research Group, December 2026.

Langton's ant is a two-state turmite on the square lattice: on a white cell turn right
and flip it, on a black cell turn left and flip it, and step forward. From an empty
plane it wanders, then locks onto a period-104 highway after 9,977 or 9,978 steps. Von
Neumann's 29-state automaton is the substrate he built a self-reproducing machine on in
1966, and he stopped at a block diagram for the construction unit.

This repository is the paper that puts the two side by side around one question: does
reading a cell have to change it. It carries the paper, the figures, the dataset behind
its onset measurements, and the test suites that produced every number in it.

The paper is 36 chapters and 21 figures. Two files carry it:

- `paper/where-von-neumann-stopped.md` is the source. Edit this one. It has the text and
  the 21 figure references and nothing else, so it renders the same in an editor, on
  GitHub, and in the PDF build.
- `paper/where-von-neumann-stopped.illustrated.md` is generated from it, adding the
  project logo and one banner per chapter. Do not edit it; the next build overwrites it.

## Layout

```text
paper/     the paper: source, illustrated variant, PDF, figure plates
assets/    the logo and 36 chapter banners
data/      the 100,000,000-draw k=6 onset sample, lossless
scripts/   the logo renderer, the dataset packer, the illustrated-Markdown builder
tests/     every measurement, theorem check and cell-level organ, with its outputs
```

`paper/figs/` holds the 21 paper plates plus 49 per-run onset distributions in
`paper/figs/runs/`, indexed by `paper/figs/runs/INDEX.txt`. The figure paths in the
source are relative to `paper/`, which is why the plates sit beside it rather than at
the repository root.

## Building the PDF

Two tools: `pandoc` and `wkhtmltopdf`. From the repository root:

```bash
cd paper
pandoc where-von-neumann-stopped.md -f markdown -t html5 -s \
    --metadata title="Where von Neumann stopped" -o .build.html
wkhtmltopdf --enable-local-file-access .build.html where-von-neumann-stopped.pdf
rm .build.html
```

`--enable-local-file-access` is not optional. Without it wkhtmltopdf refuses to load
the plate files and every figure becomes a broken-image icon, which is what the PDF
committed here on 15 December 2026 did. With it the same source gives 21 plates and 40
pages.

The build runs in `paper/` so that the relative figure paths resolve. It does not
typeset LaTeX: `$...$` reaches the PDF as written, as it does in every build so far.

To rebuild the illustrated Markdown after editing the source:

```bash
python3 scripts/build_illustrated.py \
    --src paper/where-von-neumann-stopped.md \
    --out paper/where-von-neumann-stopped.illustrated.md \
    --assets ../assets
```

It inserts 37 image blocks and changes nothing else. Run against the 15 December
source it reproduces the illustrated file byte for byte.

## Tests

`tests/` holds two suites, both indexed in `tests/README.md` against the chapters they
serve: `tests/langton-ant/` for the clearance, lag, certificate, extra-battery,
infinite-cloud and k=6 sampling campaigns, and `tests/vn29-constructor/` for twelve
ordered suites on the 29-state machine. Each suite keeps its source and the outputs it
produced.

C compiler and Python 3 standard library. `numpy`, `scipy` and `matplotlib` are needed
only for the clearance fit and the figure rendering. Three commands that run in
seconds:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tests/vn29-constructor/09-decoder-and-recognizer/decoder.py
PYTHONDONTWRITEBYTECODE=1 python3 tests/vn29-constructor/08-n-stage-counter-sizing-law/chain4_measure.py
PYTHONDONTWRITEBYTECODE=1 python3 tests/vn29-constructor/10-parametric-organs-channel-disc-fig23/counter_fig23_ordinary.py
```

The compiled campaign binaries are not in the tree. Each suite builds its own with the
`gcc` line in its README.

## Data

`data/k6_100M_compressed/` is the whole 100,000,000-draw two-colour k=6 sample, 5.45 GB
raw, lossless-packed to 213.9 MB in ten `.k6pack.xz` files. Unpack and verify against
the per-chunk checksums:

```bash
(cd data/k6_100M_compressed && sha256sum -c packs.sha256)
python3 scripts/k6_archive.py unpack \
    --archive-dir data/k6_100M_compressed \
    --out-dir tests/langton-ant/k6-100m-sampler/repro/chunks
```

`tests/langton-ant/k6-100m-sampler/repro/chunks/` is gitignored; the unpacked 5.45 GB
never enters the repository.

## Citing

```bibtex
@misc{mynhardt2026vonneumann,
  author       = {Mynhardt, Nick},
  title        = {Where Von Neumann Stopped: A Visit Flips the Cell},
  year         = {2026},
  month        = dec,
  organization = {Stratum Research Group},
  url          = {https://github.com/Stratum-Research-Group/where-von-neumann-stopped}
}
```

<!-- Two things to settle before this goes up:
     1. No LICENSE file today. Add one, or state the terms here, so a reader knows
        what they may do with the code and the dataset.
     2. If the historical archive moves to its own repository, say where it went,
        in one line, above Citing. -->
