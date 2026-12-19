# A399997: 18 marks in {0,...,153} give at most 133 distinct distances (computer-assisted)

**Status: the lower bound is proved. The upper bound is computer-assisted, not refereed, and not yet fully reproduced by an independent program.** Together they give A399997(18) = 133. On 20 December 2026 the OEIS entry listed terms through a(17) = 117.

- Summary: [A399997-18-marks.pdf](A399997-18-marks.pdf) (3 pages).
- Argument: [package/oeis-round5/RulerProof.md](package/oeis-round5/RulerProof.md), with the pruning rules in the numbered notes beside it.
- Solvers: [package/](package/). Full archive with all logs, audits and checksums: [A399997-evidence.zip](A399997-evidence.zip).

## The result

**Lower bound (proved).** These 18 marks have 133 distinct positive differences:

    0 2 7 15 16 19 42 66 72 94 104 115 133 135 140 148 149 152

The first twelve form a perfect difference set modulo 133, and the other six repeat the first six at offset 133. Page 2 of the PDF gives a check by hand.

**Upper bound (computer-assisted).** A set with at least 134 distinct differences must have span L between 134 and 153, with at most 19 repeated differences and at most L - 134 missing ones. An exhaustive search from both endpoints, pruned with bounds from a squared exponential sum, excludes every span: 559 jobs, 291,305,170,012 recursion steps.

## Review (20 December 2026)

**Checked**

- The ruler was recounted directly. The reduction and the exponential-sum identity were checked by hand.
- All archive checksums match, and the archive's own audits report 559 of 559 jobs. A separate count of the raw logs for spans 149 to 153 found all 544 jobs, with no gaps and no hits.
- **Recomputed jobs.** Eleven jobs at spans 149 to 153, covering three of the solvers, were rerun on a different machine (Linux, .NET 10). Every step count equals the logged one exactly. See [review/recomputed-jobs.log](review/recomputed-jobs.log).
- **Known term.** Three solvers find J. Dong's 17-mark set with 117 differences when restricted to the job containing it. One solver also excludes 118 for 17 marks at span 130. This is not a full recomputation of a(17). See [review/known-terms.log](review/known-terms.log).
- **Planted rulers.** We generated 18-mark rulers with 127 or 128 differences at spans 150 to 153 and asked the solvers to find that score in the job containing each one. 5 runs found a ruler, 3 hit a 280-second time limit, and none wrongly reported an exclusion. See [review/planted-rulers.log](review/planted-rulers.log).
- **Separate program.** [review/independent_search.cpp](review/independent_search.cpp) shares no code with the solvers, though it uses the same kind of bound. It reproduces a(3) to a(13) and excludes 134 for 18 marks at spans 134 to 142.

**Not checked**

- The detailed pruning rules were read, not proved again line by line. The solvers share much of this logic.
- No separate program has covered spans 143 to 153. A full second run of spans 150 to 153 with the original solvers was not complete at the time of writing.

## Running it

`package/oeis-round5/FreshSearch.ps1` (PowerShell 7, x64 with AVX2 and BMI2) repeats the whole search. On Linux, put one solver `.cs` file beside `review/Runner.cs` and `review/Runner.csproj`, build with `dotnet build -c Release`, and pass `marks target span part parts logfile`. Runner.cs calls the class `RulerFocus`; for `17-Ruler.cs` change that to `RulerShift`. The split solvers reject small spans.

## Credit

The search and argument were produced by OpenAI's GPT (Codex) at Mark Vladimir Prizmic's request. The endpoint search was inspired by Jason (Haoxuan) Dong's proof that a(17) = 117, linked from the OEIS entry. The review was done with Claude (Anthropic).
