#!/usr/bin/env python3
"""Export one small PNG per run of the onset dataset, plus an index.

Reads the run outputs that are already on disk and plots them. It recomputes
nothing: every number drawn here is read from a file whose name appears in the
index. A run whose output is not on disk in a plottable form gets no PNG and a
line in the index saying why.

Usage:
    python3 code/export_run_pngs.py                 # everything
    python3 code/export_run_pngs.py --skip-k6       # skip the 100,000,000-draw sample
    python3 code/export_run_pngs.py --outdir figs/runs

Writes <outdir>/*.png and <outdir>/INDEX.txt
"""
import argparse
import csv
import glob
import json
import os
import sys

import numpy as np

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMMARY = 'results/summary_all.txt'
FIG = dict(figsize=(6.0, 3.6), dpi=110)


def rel(p):
    return os.path.relpath(p, ROOT)


def find_hist(name):
    for c in ('results/onset_hist_%s.csv' % name, 'results/%s_hist.csv' % name,
              'out/%s__hist.csv' % name, 'out/%s_hist.csv' % name):
        p = os.path.join(ROOT, c)
        if os.path.exists(p):
            return p
    return None


def read_hist(path):
    """(onset, count) pairs from a histogram CSV. Accepts comma or whitespace."""
    rows = []
    with open(path) as fh:
        for ln in fh:
            ln = ln.strip()
            if not ln or ln.startswith('s,'):
                continue
            parts = ln.split(',') if ',' in ln else ln.split()
            if len(parts) < 2:
                continue
            try:
                s, c = int(parts[0]), int(parts[1])
            except ValueError:
                continue
            if c:
                rows.append((s, c))
    rows.sort()
    return rows


def read_draws(path, limit=None):
    """Onset values from a per-draw file. Handles both file styles in the repo."""
    vals = []
    with open(path) as fh:
        for ln in fh:
            if limit is not None and len(vals) >= limit:
                break
            if ' onset ' in ln:                      # k = 6 chunk lines
                try:
                    vals.append(int(ln.split(' onset ')[1].split()[0]))
                except (IndexError, ValueError):
                    pass
            elif ' s=' in ln:                        # one-run-at-a-time lines
                try:
                    vals.append(int(ln.split(' s=')[1].split()[0]))
                except (IndexError, ValueError):
                    pass
    return vals


def bar_plot(rows, path, title, xlabel, ylabel, note):
    fig, ax = plt.subplots(**FIG)
    xs = [r[0] for r in rows]
    ys = [r[1] for r in rows]
    if len(xs) <= 400:
        ax.bar(xs, ys, width=max(1.0, (xs[-1] - xs[0]) / max(len(xs), 1) * 0.8))
    else:
        ax.step(xs, ys, where='mid')
    ax.set_yscale('log')
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=9)
    ax.tick_params(labelsize=8)
    if note:
        ax.annotate(note, xy=(0.99, 0.95), xycoords='axes fraction', ha='right', va='top',
                    fontsize=7, color='0.25')
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def hist_from_draws(vals):
    counts = {}
    for v in vals:
        counts[v] = counts.get(v, 0) + 1
    return sorted(counts.items())


def summary_order():
    names = []
    with open(os.path.join(ROOT, SUMMARY)) as fh:
        for i, ln in enumerate(fh):
            if i < 2:
                continue
            parts = ln.split()
            if parts:
                names.append(parts[0])
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--outdir', default='figs/runs')
    ap.add_argument('--skip-k6', action='store_true', help='skip the 100,000,000-draw k=6 sample')
    ap.add_argument('--k6-max-chunks', type=int, default=0, help='use only the first N k=6 chunk files')
    args = ap.parse_args()
    outdir = os.path.join(ROOT, args.outdir)
    os.makedirs(outdir, exist_ok=True)

    index = []
    made = 0

    # ---- 1. exhaustive configurations, in the order of the results table
    for name in summary_order():
        hist = find_hist(name)
        png = '%s.png' % name
        if hist is None:
            index.append((name, '-', 'not plotted: no histogram on disk for this configuration',
                          '', ''))
            continue
        rows = read_hist(hist)
        if not rows:
            index.append((name, '-', 'not plotted: %s holds no onset (nothing certified in this '
                          'configuration)' % rel(hist), '', ''))
            continue
        total = sum(c for _, c in rows)
        top = rows[-1][0] if rows else 0
        bar_plot(rows, os.path.join(outdir, png),
                 '%s  exhaustive' % name,
                 'onset (steps)', 'configurations',
                 '%s configurations\ncensus maximum %s' % (format(total, ','), format(top, ',')))
        index.append((name, png, 'onset histogram, exhaustive',
                      '%s (%s configurations, census maximum %s)' % (rel(hist), format(total, ','), format(top, ',')),
                      ''))
        made += 1

    # ---- 2. sampled runs whose per-draw onsets are on disk
    sampled = [
        ('n3_k4_validation_100k', 'out/cap_raise/val_n3_k4_100k.txt',
         'three colours k = 4, 100,000 draws, sampler validation'),
        ('n3_k5_sample_200k', 'out/cap_raise/n3_k5_sample_200k.txt',
         'three colours k = 5, 200,000 draws'),
        ('n3_k5_sample_1m', 'out/cap_raise/n3_k5_sample_1m.txt',
         'three colours k = 5, 1,000,000 draws'),
        ('n4_k3_RRLR_cap5M', 'out/cap_raise/n4_k3_RRLR_cap5M.txt',
         'four colours k = 3 rule RRLR, 5,000 draws at a 5,000,000-step cap'),
        ('n4_k3_LLRL_cap5M', 'out/cap_raise/n4_k3_LLRL_cap5M.txt',
         'four colours k = 3 rule LLRL, 5,000 draws at a 5,000,000-step cap'),
        ('n4_k3_RLRL_cap5M', 'out/cap_raise/n4_k3_RLRL_cap5M.txt',
         'four colours k = 3 rule RLRL, 5,000 draws at a 5,000,000-step cap'),
        ('n4_k3_LRLR_cap5M', 'out/cap_raise/n4_k3_LRLR_cap5M.txt',
         'four colours k = 3 rule LRLR, 5,000 draws at a 5,000,000-step cap'),
        ('n4_k3_RRRL_capped_cap5M', 'out/cap_raise/n4_k3_RRRL_capped_cap5M.txt',
         'four colours k = 3 rule RRRL, the 2,002 configurations that hit the 5,000-step cap'),
        ('n4_k3_LLLR_capped_cap5M', 'out/cap_raise/n4_k3_LLLR_capped_cap5M.txt',
         'four colours k = 3 rule LLLR, the 2,002 configurations that hit the 5,000-step cap'),
    ]
    for name, src, desc in sampled:
        path = os.path.join(ROOT, src)
        png = '%s.png' % name
        if not os.path.exists(path):
            index.append((name, '-', 'not plotted: %s is not on disk' % src, '', ''))
            continue
        vals = read_draws(path)
        if not vals:
            index.append((name, '-', 'not plotted: no onset values in %s' % src, '', ''))
            continue
        rows = hist_from_draws(vals)
        bar_plot(rows, os.path.join(outdir, png), '%s  sampled' % name,
                 'onset (steps)', 'draws',
                 '%s draws\nlargest seen %s (not a maximum)' % (format(len(vals), ','), format(rows[-1][0], ',')))
        index.append((name, png, 'onset histogram, %s' % desc,
                      '%s (%s draws, largest seen %s, not a maximum)'
                      % (src, format(len(vals), ','), format(rows[-1][0], ',')), ''))
        made += 1

    # ---- 3. the k = 6 sample, from its chunk files (resumable: the cache is rewritten as it goes)
    if not args.skip_k6:
        chunks = sorted(glob.glob(os.path.join(ROOT, 'out/k6/p50_6x6/c*_onsets.txt')))
        if args.k6_max_chunks:
            chunks = chunks[:args.k6_max_chunks]
        cache = os.path.join(outdir, '.k6_cache.npz')
        counts = np.zeros(1, dtype=np.int64)
        done = 0
        if os.path.exists(cache):
            d = np.load(cache)
            counts = d['counts'].copy()
            done = int(d['done'])
            print('resuming the k = 6 figure at chunk %d of %d' % (done, len(chunks)))
        if done < len(chunks):
            print('reading %d chunk files for the k = 6 figure; it reads every byte, so it takes a few minutes'
                  % (len(chunks) - done))
            try:
                import io
                import pandas as pd
            except ImportError:
                pd = None
            for i in range(done, len(chunks)):
                on = None
                if pd is not None:
                    try:
                        with open(chunks[i], 'rb') as fh:
                            data = fh.read()
                        df = pd.read_csv(io.BytesIO(data), sep=r'\s+', header=None,
                                         usecols=[3], names=['onset'], dtype={'onset': np.int64})
                        on = df['onset'].to_numpy()
                    except Exception:
                        on = None
                if on is None:
                    on = np.array(read_draws(chunks[i]), dtype=np.int64)
                if on.size:
                    if on.max() >= counts.size:
                        counts = np.concatenate([counts, np.zeros(on.max() + 1 - counts.size, dtype=np.int64)])
                    counts += np.bincount(on, minlength=counts.size)
                if (i + 1) % 25 == 0 or i + 1 == len(chunks):
                    np.savez(cache, counts=counts, done=i + 1)
                    print('  %d of %d chunks' % (i + 1, len(chunks)))
                    sys.stdout.flush()
        nz = np.nonzero(counts)[0]
        rows = [(int(v), int(counts[v])) for v in nz]
        if rows:
            bar_plot(rows, os.path.join(outdir, 'k6_2col_6x6_sampled.png'),
                     'k6_2col_6x6_sampled', 'onset (steps)', 'draws',
                     '%s draws\nlargest seen %s (not a maximum)'
                     % (format(int(counts.sum()), ','), format(rows[-1][0], ',')))
            index.append(('k6_2col_6x6_sampled', 'k6_2col_6x6_sampled.png',
                          'onset histogram, two colours k = 6, sampled',
                          'out/k6/p50_6x6/*_onsets.txt (%s draws over %d chunks, largest seen %s, not a maximum)'
                          % (format(int(counts.sum()), ','), len(chunks), format(rows[-1][0], ',')), ''))
            made += 1
        if done >= len(chunks) and os.path.exists(cache):
            os.remove(cache)

    # ---- 4. board-size sweep, one figure per rung, from the rung JSON
    rungs = []
    for p in glob.glob(os.path.join(ROOT, 'out/sweep/rung_*.json')):
        with open(p) as fh:
            rungs.append(json.load(fh))
    rungs.sort(key=lambda r: r.get('area') or 0)
    for r in rungs:
        name = 'sweep_%sx%s' % (r['W'], r['H'])
        png = '%s.png' % name
        q = [r.get('median'), r.get('q25'), r.get('q75'), r.get('q90'), r.get('q99')]
        if r.get('certified'):
            fig, ax = plt.subplots(**FIG)
            labels = ['q25', 'median', 'q75', 'q90', 'q99']
            vals = [r.get('q25'), r.get('median'), r.get('q75'), r.get('q90'), r.get('q99')]
            ax.plot(range(5), vals, 'o-')
            ax.set_xticks(range(5))
            ax.set_xticklabels(labels, fontsize=8)
            ax.set_yscale('log')
            ax.set_ylabel('onset (steps)')
            ax.set_title('%s  board-size sweep, %s certified of %s sampled'
                         % (name, format(r['certified'], ','), format(r.get('samples') or 0, ',')), fontsize=9)
            ax.tick_params(labelsize=8)
            fig.tight_layout()
            fig.savefig(os.path.join(outdir, png))
            plt.close(fig)
            index.append((name, png, 'onset quantiles, board-size sweep rung',
                          'out/sweep/rung_%sx%s.json (%s certified, censored %.3f)'
                          % (r['W'], r['H'], format(r['certified'], ','), r.get('censored_fraction') or 0), ''))
        else:
            fig, ax = plt.subplots(**FIG)
            ax.axis('off')
            ax.text(0.5, 0.5, 'no configuration certified inside the %s-step budget\n%s sampled, censored fraction %s'
                    % (format(r.get('cap') or 0, ','), format(r.get('samples') or 0, ','),
                       r.get('censored_fraction')), ha='center', va='center', fontsize=9)
            ax.set_title(name, fontsize=9)
            fig.tight_layout()
            fig.savefig(os.path.join(outdir, png))
            plt.close(fig)
            index.append((name, png, 'nothing to plot: no rung certified',
                          'out/sweep/rung_%sx%s.json (0 certified, censored fraction %s)'
                          % (r['W'], r['H'], r.get('censored_fraction')), ''))
        made += 1

    # ---- 5. runs whose output cannot carry an onset histogram
    for rel_dir in ('out/cap_raise/mc5/raw_k3_*.txt',):
        for p in sorted(glob.glob(os.path.join(ROOT, rel_dir))):
            name = os.path.basename(p)[:-4]
            index.append((name, '-',
                          'not plotted: this run records steps and period, not an onset; '
                          'nearly every draw ran the full cap without settling',
                          rel(p), ''))
    for name in ('k3_LRLRL_20k', 'k3_RLRLR_20k'):
        p = os.path.join(ROOT, 'out/cap_raise/mc5/%s.txt' % name)
        if os.path.exists(p):
            index.append((name, '-',
                          'not plotted: 5 and 6 settling events respectively, too few for a histogram; '
                          'the onsets are listed in results/five_colour_cap_raise.txt',
                          rel(p), ''))

    # ---- index
    lines = []
    lines.append('RUN FIGURES')
    lines.append('')
    lines.append('One PNG per run, in the order of the results table (results/summary_all.txt) for the')
    lines.append('exhaustive configurations, then the sampled runs, then the board-size sweep.')
    lines.append('')
    lines.append('What a PNG shows: the number of configurations or draws at each onset, on a log count')
    lines.append('axis, read straight from the file named on its line. Nothing is smoothed, binned or')
    lines.append('recomputed, and no run is drawn from a model of itself.')
    lines.append('')
    lines.append('What a PNG does not show: how the run was produced, whether the sampler is right, or')
    lines.append('anything about configurations that were not in the run. For an exhaustive run the')
    lines.append('right-hand end is a census maximum; for a sampled run the right-hand end is the largest')
    lines.append('value in the sample and is labelled as such, and it bounds nothing.')
    lines.append('')
    lines.append('%-28s %-32s %s' % ('run', 'png', 'source and what it holds'))
    for name, png, desc, src, _ in index:
        lines.append('%-28s %-32s %s' % (name, png, (desc + ('  ' + src if src else '')).strip()))
    lines.append('')
    lines.append('%d figures written to %s' % (made, args.outdir))
    with open(os.path.join(outdir, 'INDEX.txt'), 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    print('\n%d figures written to %s' % (made, args.outdir))


if __name__ == '__main__':
    main()
