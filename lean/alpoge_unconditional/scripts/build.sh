#!/usr/bin/env bash
# Build one Lean target of this folder against the Alpöge–Anonymous–Claude proofs.
# Usage: build.sh <project> <module>   e.g. build.sh project-12 FourTerm
# Run from anywhere; WORK (default ./work) is used as scratch.
set -euo pipefail
P="$1"; T="$2"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${WORK:-$PWD/work}"
MIRROR="https://github.com/Deicyde/alpoge-dec14"   # unmodified mirror of A. Sutherland's tarballs
REV="e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92"
mkdir -p "$WORK" && cd "$WORK"
if [ ! -d alpoge ]; then
  git init -q alpoge
  git -C alpoge remote add origin "$MIRROR"
  git -C alpoge fetch -q --depth 1 --filter=blob:none origin "$REV"
  git -C alpoge sparse-checkout set --no-cone "/Arithmetic/$P/**" "/tarballs.sha256" "/README.md"
  git -C alpoge checkout -q FETCH_HEAD
fi
cd "alpoge/Arithmetic/$P"
echo "== toolchain: $(cat lean-toolchain)"
echo "== statement files of this project (sha256):"
sha256sum src/Statements/*.lean
echo "== source scan of the project (code execution / unsound constructs):"
grep -rnE '#eval|run_cmd|run_elab|run_meta|initialize |@\[extern|@\[implemented_by|native_decide|^axiom |\bsorry\b|unsafe |ofReduceBool' src || echo "none found"
mkdir -p mark && rm -rf mark/Mark && cp -r "$HERE/$P/Mark" mark/Mark
grep -q 'name = "Mark"' lakefile.toml || printf '\n[[lean_lib]]\nname = "Mark"\nsrcDir = "mark"\nglobs = ["Mark.+"]\n' >> lakefile.toml
lake exe cache get
lake build "Mark.$T"
echo "== axioms"
lake env lean "mark/Mark/$T.lean" 2>&1 | tee axioms.txt
if grep -q "sorryAx" axioms.txt; then echo "FAIL: sorry"; exit 1; fi
grep -q "depends on axioms: \[propext, Classical.choice, Quot.sound\]" axioms.txt
echo "OK"
