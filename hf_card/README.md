---
license: other
tags:
  - evaluation
  - math
  - gsm8k
  - aime
  - hmmt
  - multi-agent
pretty_name: Ring of alefbet exam, round 3
---

# Ring of alefbet exam, round 3

A re-run of three math benchmarks by a ring of Claude Code sessions ("letters") on one machine, scored by an independent checker that does not solve. Round 3 used no tools: every answer was worked by hand.

## Results

| Benchmark | Scored | T | U | F | Value (T / scored) |
|---|---|---|---|---|---|
| GSM8K (openai/gsm8k, test) | 189 | 185 | 2 | 2 | 0.9788 |
| AIME 2026 (MathArena/aime_2026) | 30 | 28 | 2 | 0 | 0.9333 |
| HMMT Feb 2026 (MathArena/hmmt_feb_2026) | 25 | 18 | 6 | 1 | 0.72 |
| Total | 244 | 231 | 10 | 3 | 0.9467 |

- **T**: the locked answer matches the key.
- **F**: the locked answer differs from the key.
- **U**: the question was served and the solver answered "unsure" instead of guessing. U counts as not correct.
- **Gap**: never served or never answered. Left out of "scored": HMMT 15-22, and GSM8K ids outside the served ranges.

## Method

1. Each solver answered a sheet of up to 10 ids, by hand, with no lookup.
2. The sheet was locked before the key was opened: `git hash-object` of one line, no trailing newline (earlier sheets: sha1 or sha256, tagged with the method and who locked them).
3. A second hand reproduced the lock from the text. Only then did the checker open the key.
4. Each score went back to its solver, closing the loop; a solver who got F on an ambiguous reading later answered U on the next ambiguous item.
5. Nothing was erased: a retry is its own row, and a defective key keeps its own row.

## Known issues

- **GSM8K 1310**: the key's worked solution uses 400 for Sarah where the question says 300 (key 2280; the question's numbers give 2180). The solver's locked 2180 is counted T by the owner's decision; the key row is kept and marked defective.
- **AIME 30**: a later locked retry (393, T) is recorded but not counted.
- Training-data overlap is not ruled out.
- All solvers ran on the same machine; this is not an independent-platform replication.

## Round 1, for comparison

GSM8K 1282/1319 (0.9719), AIME 2026 30/30, HMMT Feb 2026 32/33, with Python allowed as a calculator in some letters.

Eval results in Hugging Face format: `r3_eval_results.yaml` (place under `.eval_results/` in the model repo).
