#!/usr/bin/env bash
#
# 02_sort.sh - move where-von-neumann-stopped from its current tree to the
#              target tree described in 04_layout.txt.
#
#   ./02_sort.sh                  dry run: print every command, change nothing
#   ./02_sort.sh --apply          do it; stages the changes, makes no commit
#   ./02_sort.sh --apply --no-delete
#                                 do the moves, skip every deletion
#
# Run from anywhere inside the repository. Modified or staged files stop the run;
# untracked files (this script, for one) are allowed. Nothing is committed: you
# review `git status` and commit. To undo everything before you commit:
#   git reset --hard && git clean -fd
#
# Every step is idempotent. A step whose destination already exists and whose
# source is gone prints "already done" and is skipped, so the script can be run
# again after committing. A destination collision or a missing source stops the
# run with exit 1 and names the step it stopped on.
#
# This file is self-contained: it installs scripts/build_illustrated.py itself.
#
set -euo pipefail

APPLY=0
NO_DELETE=0

usage() { sed -n '3,23p' "$0" | sed 's/^# \{0,1\}//'; }

for arg in "$@"; do
    case "$arg" in
        --apply)     APPLY=1 ;;
        --dry-run)   APPLY=0 ;;
        --no-delete) NO_DELETE=1 ;;
        -h|--help)   usage; exit 0 ;;
        *)           printf '02_sort.sh: unknown argument: %s\n\n' "$arg" >&2; usage >&2; exit 2 ;;
    esac
done

STEP=0
say() { printf '%s\n' "$*"; }

run() {
    STEP=$((STEP + 1))
    printf '[%02d] %s\n' "$STEP" "$*"
    if [ "$APPLY" -eq 1 ]; then
        if ! "$@"; then
            printf '\nSTEP %02d FAILED: %s\n' "$STEP" "$*" >&2
            printf 'Nothing was committed. To get back to the last commit:\n' >&2
            printf '    git reset --hard && git clean -fd\n' >&2
            exit 1
        fi
    fi
}

skip() { printf '     already done: %s\n' "$*"; }

abort() {
    printf '\nABORT: %s\n' "$*" >&2
    if [ "$APPLY" -eq 1 ]; then
        printf 'The working tree may be partly sorted. Nothing was committed.\n' >&2
        printf 'To get back to the last commit: git reset --hard && git clean -fd\n' >&2
    fi
    exit 1
}

# move <src> <dst>
move() {
    local src="$1" dst="$2"
    if [ ! -e "$src" ] && [ -e "$dst" ]; then skip "$dst"; return 0; fi
    if [ ! -e "$src" ]; then abort "source missing and destination missing: $src"; fi
    if [ -e "$dst" ]; then abort "both source and destination exist: $src -> $dst"; fi
    run git mv -- "$src" "$dst"
}

# remove <path>
remove() {
    local p="$1"
    if ! git ls-files --error-unmatch -- "$p" >/dev/null 2>&1 && [ ! -e "$p" ]; then
        skip "$p"
        return 0
    fi
    run git rm -q -r -- "$p"
}

# remove_matching <dir> <glob> - remove tracked files directly in <dir>
remove_matching() {
    local dir="$1" pat="$2" n f
    local -a hits=()
    while IFS= read -r -d '' f; do hits+=("$f"); done \
        < <(find "$dir" -maxdepth 1 -type f -name "$pat" -print0 2>/dev/null | sort -z)
    n=${#hits[@]}
    if [ "$n" -eq 0 ]; then skip "$dir/$pat"; return 0; fi
    run git rm -q -- "${hits[@]}"
}

# move_matching <srcdir> <dst> <glob...> - move top-level files of srcdir into dst.
# In a dry run on an unsorted tree the rename of 0_Sort has not happened yet, so
# the files are read from PLAN_FALLBACK and shown at the path they will have.
move_matching() {
    local src="$1" dst="$2" pat look="$1" f
    shift 2
    local -a hits=() shown=() pats=()
    [ -d "$look" ] || look="${PLAN_FALLBACK:-$look}"
    for pat in "$@"; do pats+=(-o -name "$pat"); done
    while IFS= read -r -d '' f; do hits+=("$f"); done \
        < <(find "$look" -maxdepth 1 -type f \( "${pats[@]:1}" \) -print0 2>/dev/null | sort -z)
    if [ "${#hits[@]}" -eq 0 ]; then skip "$src/* -> $dst/"; return 0; fi
    for f in "${hits[@]}"; do shown+=("${f/#$look/$src}"); done
    run mkdir -p -- "$dst"
    if [ "$APPLY" -eq 1 ]; then
        run git mv -- "${hits[@]}" "$dst/"
    else
        STEP=$((STEP + 1))
        printf '[%02d] git mv -- <%d file(s)> %s/\n' "$STEP" "${#shown[@]}" "$dst"
        printf '     %s\n' "${shown[@]}"
    fi
}

# write_generator - install scripts/build_illustrated.py if it is not there yet.
write_generator() {
    if [ -f scripts/build_illustrated.py ]; then
        skip 'scripts/build_illustrated.py'
        return 0
    fi
    STEP=$((STEP + 1))
    printf '[%02d] write scripts/build_illustrated.py\n' "$STEP"
    if [ "$APPLY" -eq 1 ]; then
        mkdir -p scripts
        cat > scripts/build_illustrated.py <<'PYEOF'
#!/usr/bin/env python3
"""Insert the project logo and one chapter banner per chapter into the clean paper source.

The illustrated Markdown is a presentation variant: the clean source plus 37
centered <img> blocks (1 logo + 1 per chapter). Nothing else changes.

    python3 scripts/build_illustrated.py \
        --src paper/where-von-neumann-stopped.md \
        --out paper/where-von-neumann-stopped.illustrated.md \
        --assets ../assets

Exit status 0 on success, 2 if the source does not contain the 36 chapter
headings the banners need.
"""
import argparse
import os
import re
import sys

LOGO_ALT = "Where Von Neumann Stopped, A Visit Flips the Cell \u2014 Stratum Research Group"
CHAPTER = re.compile(r"^# (\d+) (.+)$")
CHAPTERS = 36


def block(src, alt):
    return [
        '<p align="center">',
        '  <img src="%s" alt="%s" width="720" />' % (src, alt),
        '</p>',
        '',
    ]


def build(text, assets):
    lines = text.split("\n")
    while lines and lines[0] == "":
        lines.pop(0)               # the logo block takes the place of the leading blank lines
    out = block(assets + "/logo.jpg", LOGO_ALT)
    i = 0
    seen = 0
    while i < len(lines):
        m = CHAPTER.match(lines[i])
        if m and int(m.group(1)) == seen + 1:
            seen += 1
            num, title = int(m.group(1)), m.group(2)
            out.append(lines[i])
            i += 1
            if i < len(lines) and lines[i] == "":
                out.append(lines[i])
                i += 1
            out.extend(block("%s/chapters/ch%02d.jpg" % (assets, num),
                             "Chapter %d: %s \u2014 Stratum Research Group" % (num, title)))
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out), seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--assets", default="assets",
                    help="path from the output file's directory to assets/ (default: assets)")
    a = ap.parse_args()
    text = open(a.src, encoding="utf-8").read()
    out, seen = build(text, a.assets.rstrip("/"))
    if seen != CHAPTERS:
        sys.stderr.write("error: found %d chapter headings, expected %d\n" % (seen, CHAPTERS))
        return 2
    d = os.path.dirname(a.out)
    if d:
        os.makedirs(d, exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
PYEOF
        git add scripts/build_illustrated.py
    fi
}

# ---------------------------------------------------------------- preflight
# Everything here runs before a single file moves.

say 'preflight'

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || abort 'not a git working tree'
cd "$(git rev-parse --show-toplevel)"

if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
    abort 'working tree has modified or staged files; commit or stash first'
fi

if [ -e where-von-neumann-stopped.md ] && [ -e paper/where-von-neumann-stopped.illustrated.md ]; then
    abort 'both the old and the new paper paths exist; this tree is in neither state'
elif [ -e where-von-neumann-stopped.md ]; then
    STATE=unsorted
elif [ -e paper/where-von-neumann-stopped.illustrated.md ]; then
    STATE=sorted
else
    abort 'cannot find the paper at either the old or the new path'
fi
say "     tree state: $STATE"

if [ "$STATE" = unsorted ]; then
    for p in README.md \
             where-von-neumann-stopped.md \
             where-von-neumann-stopped.pdf \
             paper/where-von-neumann-stopped-20261215-1830-6956e975.md \
             paper/vn-paper-20261215-1830-5f5cbac1.pdf \
             paper/vn-paper-figures-21-20261215-1740.zip \
             assets/chapters assets/logos assets/logo.jpg \
             data/k6_100M_compressed scripts tests 0_Sort figs paper/figs; do
        [ -e "$p" ] || abort "expected path missing: $p"
    done

    n_jpg=$(find assets/chapters -maxdepth 1 -name '*.jpg' | wc -l)
    n_png=$(find assets/chapters -maxdepth 1 -name '*.png' | wc -l)
    n_ljpg=$(find assets/logos -maxdepth 1 -name '*.jpg' | wc -l)
    n_lpng=$(find assets/logos -maxdepth 1 -name '*.png' | wc -l)
    n_zip=$(find 0_Sort -name '*.zip' | wc -l)
    n_bin=$(find 0_Sort -name '*.zip.bin' | wc -l)
    n_ziptop=$(find 0_Sort -maxdepth 1 -name '*.zip' | wc -l)

    [ "$n_jpg" = 36 ]     || abort "assets/chapters: expected 36 .jpg, found $n_jpg"
    [ "$n_png" = 36 ]     || abort "assets/chapters: expected 36 .png, found $n_png"
    [ "$n_ljpg" = 7 ]     || abort "assets/logos: expected 7 .jpg, found $n_ljpg"
    [ "$n_lpng" = 7 ]     || abort "assets/logos: expected 7 .png, found $n_lpng"
    [ "$n_zip" = 148 ]    || abort "0_Sort: expected 148 .zip, found $n_zip"
    [ "$n_bin" = 10 ]     || abort "0_Sort: expected 10 .zip.bin, found $n_bin"
    [ "$n_ziptop" = 144 ] || abort "0_Sort: expected 144 .zip at top level, found $n_ziptop"
    say "     counts ok: 36+36 chapter banners, 7+7 logos, $n_zip zips ($n_ziptop at top level), $n_bin .zip.bin"

    # The deletion of figs/ is only safe if it is byte-identical to paper/figs/.
    if diff -r figs paper/figs >/dev/null 2>&1; then
        say '     figs/ is byte-identical to paper/figs/ (deletion safe)'
    else
        abort 'figs/ differs from paper/figs/; refusing to delete either one'
    fi

    if [ -f scripts/build_illustrated.py ]; then
        say '     scripts/build_illustrated.py is present'
    else
        say '     scripts/build_illustrated.py is absent and will be installed'
    fi
else
    for p in README.md paper/where-von-neumann-stopped.md \
             paper/where-von-neumann-stopped.illustrated.md \
             paper/where-von-neumann-stopped.pdf paper/figs \
             archive archive/snapshots assets/chapters data/k6_100M_compressed tests; do
        [ -e "$p" ] || abort "expected target path missing: $p"
    done
    say '     target shape is present; every step below should report "already done"'
fi

# ---------------------------------------------------------------- the sort
say ''
say "steps (mode: $([ "$APPLY" -eq 1 ] && echo apply || echo 'dry run')$([ "$NO_DELETE" -eq 1 ] && echo ', deletions off'))"

say ''
say 'paper/ - one canonical source, one generated variant, one PDF, one figures tree'

# Keep a copy of the illustrated file so the regenerated one can be checked against
# it: the only difference allowed is the asset path prefix on its 37 image lines.
if [ "$APPLY" -eq 1 ] && [ -e where-von-neumann-stopped.md ]; then
    cp where-von-neumann-stopped.md .sort-before.md || abort 'could not stage the comparison copy'
fi

move where-von-neumann-stopped.md                               paper/where-von-neumann-stopped.illustrated.md
move paper/where-von-neumann-stopped-20261215-1830-6956e975.md  paper/where-von-neumann-stopped.md
move where-von-neumann-stopped.pdf                              paper/where-von-neumann-stopped.pdf
move paper/vn-paper-figures-21-20261215-1740.zip                paper/vn-paper-figures-21.zip

say ''
say 'archive/ - 0_Sort renamed, its 158 archive files separated from its notes'

PLAN_FALLBACK=0_Sort
move 0_Sort archive
move_matching archive archive/snapshots '*.zip' '*.zip.bin'
move_matching archive archive/superseded '*.md' '*.pdf'

if [ "$NO_DELETE" -eq 0 ]; then
    say ''
    say 'deletions - each one is listed with its size and reason in 01_inventory.txt'

    # 5,718,359 bytes: byte-identical to paper/figs/, checked above.
    remove figs

    # 8,652,557 bytes: byte-identical to the PDF kept at paper/.
    remove paper/vn-paper-20261215-1830-5f5cbac1.pdf

    # 56,466,360 bytes: PNG banners and logos. No Markdown references them, the
    # JPGs are the same 1376x768 render, and scripts/build_logos.py rebuilds both.
    remove_matching assets/chapters '*.png'
    remove_matching assets/logos '*.png'
    remove assets/logo.png
    remove assets/where_von_neumann_stopped_logo.png

    # 435,906 bytes: byte-identical to assets/logo.jpg.
    remove assets/where_von_neumann_stopped_logo.jpg

    # 143,800 bytes: compiled campaign binaries, rebuilt with gcc.
    remove tests/langton-ant/lag-and-certificate/repro/antwork/antx
    remove tests/langton-ant/extra-battery-and-cloud/repro/antbattery/src/ant
    remove tests/langton-ant/extra-battery-and-cloud/repro/antbattery/src/antwave
    remove tests/langton-ant/k6-100m-sampler/c-fast-path/onset_s
    remove tests/langton-ant/clearance-campaign/repro/clearance/src/antsim
    remove tests/vn29-constructor/12-e0-theorem-periods-copy-pairbank/repro/print_first_hit
    remove tests/vn29-constructor/12-e0-theorem-periods-copy-pairbank/repro/search_two_write_copy
else
    say ''
    say 'deletions skipped (--no-delete)'
fi

say ''
say '.gitignore - keep the rebuilt binaries out of the tree next time'
if grep -q 'antwork/antx' .gitignore 2>/dev/null; then
    skip '.gitignore'
else
    STEP=$((STEP + 1))
    printf '[%02d] append 7 build outputs to .gitignore\n' "$STEP"
    if [ "$APPLY" -eq 1 ]; then
        cat >> .gitignore <<'EOF'

# Compiled campaign binaries (built with gcc; see tests/README.md)
/tests/langton-ant/lag-and-certificate/repro/antwork/antx
/tests/langton-ant/extra-battery-and-cloud/repro/antbattery/src/ant
/tests/langton-ant/extra-battery-and-cloud/repro/antbattery/src/antwave
/tests/langton-ant/k6-100m-sampler/c-fast-path/onset_s
/tests/langton-ant/clearance-campaign/repro/clearance/src/antsim
/tests/vn29-constructor/12-e0-theorem-periods-copy-pairbank/repro/print_first_hit
/tests/vn29-constructor/12-e0-theorem-periods-copy-pairbank/repro/search_two_write_copy
EOF
        git add .gitignore
    fi
fi

say ''
say 'the generator, and the illustrated file it produces'

write_generator

if [ "$APPLY" -eq 1 ] && [ -f .sort-before.md ] && [ -e paper/where-von-neumann-stopped.md ]; then
    # The illustrated file now sits one directory down, so its 37 image paths must
    # be rewritten from assets/ to ../assets/. That is the only change the move is
    # allowed to make to it. Build to a scratch file first and install it only if
    # the check passes, so a wrong generator can never overwrite the paper.
    STEP=$((STEP + 1))
    printf '[%02d] python3 scripts/build_illustrated.py --src paper/where-von-neumann-stopped.md --out .sort-new.md --assets ../assets\n' "$STEP"
    if python3 scripts/build_illustrated.py \
            --src paper/where-von-neumann-stopped.md \
            --out .sort-new.md --assets ../assets; then
        changed=$(diff .sort-before.md .sort-new.md | grep -c '^[<>]' || true)
        if [ "$changed" = 74 ]; then
            mv .sort-new.md paper/where-von-neumann-stopped.illustrated.md
            git add -- paper/where-von-neumann-stopped.illustrated.md
            say '     ok: 37 image paths rewritten, nothing else changed'
        else
            say "     WARNING: the regenerated file differs on $changed lines, expected 74."
            say '              The illustrated file is left as it was, with asset paths that'
            say '              no longer resolve from paper/. Fix them before you commit.'
            rm -f .sort-new.md
        fi
    else
        say '     WARNING: the generator failed; the illustrated file is unchanged.'
        rm -f .sort-new.md
    fi
    rm -f .sort-before.md
else
    say '     nothing to regenerate'
fi

say ''
say 'done'
if [ "$APPLY" -eq 1 ]; then
    tracked=$(git status --porcelain --untracked-files=no | wc -l)
    if [ "$tracked" -eq 0 ]; then
        say 'no tracked changes: the tree is already sorted.'
    else
        say "staged changes: $tracked paths"
    fi
    say 'nothing is committed. README.md is untouched - see README.template.md.'
    say 'review with:  git status --short | head -40   and   git diff --cached --stat'
else
    say 'dry run: nothing changed. Re-run with --apply to perform the steps above.'
fi
