# Accuracy audit, first pass (2026-11-02)

**Scope:** 100 Security+ and 99 CCNA multiple-choice questions, sampled at random (seed 20261102), proportional by domain. Sample and keys in `sample.json`; owner review sheet in `review-sheet.md`.

**Method:** an AI second pass (Claude) read every sampled question against its keyed answer. This is NOT an expert review and shares blind spots with the AI that wrote the bank. It catches obvious errors only.

## Results
- Definite wrong keys: **0 of 199**. (Statistically, 0 of 199 only says the true error rate is probably under ~1.5%, and only for what an AI reviewer can detect.)
- Ambiguous or weak items: 5 of 199 (2.5%): S2, S18, S69, C11, C35. Details are marked FLAG in `review-sheet.md`.
- Not checked: the `wrong[]` explanations, objective mapping, and the exam-version tags.

## The bigger finding: question type, not correctness
| | Security+ | CCNA |
|---|---|---|
| Definition-template items ("described as:", "what is 'X'?") | 82% | 85% |
| Items with an exhibit | 0% | 2% |
| Long scenario stems | 1% | 0% |

Real exams lean on scenarios, exhibits and performance tasks. This bank mostly tests whether you recognise a definition, so a high score here overstates exam readiness. Many wrong options are drawn from unrelated topics, so items can be solved by elimination (e.g. S51, S77, S78, S84). Correct-answer position is balanced (25% each) and the correct option is the longest only 23-24% of the time, so there is no positional or length giveaway.

## Recommendations
1. Treat this bank as recall and vocabulary practice; rely on official practice tests for readiness (the readiness gate already requires one).
2. Add scenario and exhibit questions per objective, starting with Security+ and CCNA. Target at least 30% scenario items.
3. Owner spot-check: fill in `review-sheet.md` for the 40 flagged-first items, then report the error rate here.
