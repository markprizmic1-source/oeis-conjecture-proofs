import Lake
open Lake DSL

package openaiUnconditional where
  leanOptions := #[⟨`autoImplicit, false⟩]

-- Same Mathlib commit as openai/math at 0a7d702 (lean/lake-manifest.json).
require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "d13f23b723b8a846827a245b89c10fc7d3f11612"

-- OpenAI's modules, copied from openai/math by scripts/fetch_oai.sh (Apache-2.0).
lean_lib OAI
lean_lib MarkPort
-- Mathlib v4.36.0 files for the prime number theorem, backported to Mathlib d13f23b7 (Apache-2.0).
lean_lib Backport
-- Erdős #373 under abc (markprizmic1-source/erdos373-abc-lean 7645045; Palomar PALOMAR-2026-12-10-000029).
lean_lib Erdos373Abc
