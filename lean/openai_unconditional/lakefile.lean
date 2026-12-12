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
