# Chunk size experiment (11 test questions)

| MAX_CHARS | Chunks | Over 256-token limit | hit@1 | hit@3 | hit@5 | hit@10 |
|---|---|---|---|---|---|---|
| 400  | 235 | 0 | 27% | 73% | 100% | 100% |
| 800  | 114 | 0 | 55% | 73% | 73%  | 100% |
| 1000 | 89  | 0 | 55% | 64% | 73%  | 91%  |
| 1200 | 70  | 10 (259-285 tokens) | 45% | 91% | 100% | 100% |

## What I found
- No clear trend: results jump around because each setting cuts the text in different places.
- The income question ranked 1 at 400, 7 at 800, >10 at 1000 and 3 at 1200.
- At 1200, 10 of 70 chunks are a few tokens over the embedding model's limit, so the end of those chunks is not searchable (the full text is still sent to Claude).
- With only 11 questions, a 1-2 question difference is not strong evidence.
- The 800 row was measured before some code fixes; rerun to confirm.

## Decision (for now)
Use MAX_CHARS = 1200 and retrieve the top 5 chunks (hit@5 = 100%).
Revisit with the 30-question test set in days 25-31.