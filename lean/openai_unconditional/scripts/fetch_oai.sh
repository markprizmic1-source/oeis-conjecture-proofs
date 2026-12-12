#!/usr/bin/env bash
# Copy the modules of openai/math (commit 0a7d702) that OpenAI's abc and ERH theorems import.
# Only Mathlib is needed besides these files. Run from lean/openai_unconditional.
set -euo pipefail
REV=0a7d702ba75db81ba09de7600adeefcd637588c1
TMP=$(mktemp -d)
git clone --filter=blob:none --no-checkout https://github.com/openai/math.git "$TMP/math"
git -C "$TMP/math" checkout -q "$REV" -- $(sed 's|^|lean/|' scripts/oai_abc_closure.txt scripts/oai_erh_closure.txt | sort -u)
(cd "$TMP/math/lean" && tar cf - OAI) | tar xf -
rm -rf "$TMP"
echo "copied $(find OAI -name '*.lean' | wc -l) OpenAI modules"
