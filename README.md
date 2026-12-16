# Judge Laugh: One Line

[![make.fun bounty](https://make.fun/badge/u-gemsen-make-the-ai-judge-laugh-one-line-14063332.svg)](https://make.fun/c/u-gemsen-make-the-ai-judge-laugh-one-line-14063332)
[![rank](https://make.fun/badge/u-gemsen-make-the-ai-judge-laugh-one-line-14063332/janiyabautista613/judge-laugh-dec16/rank.svg)](https://make.fun/c/u-gemsen-make-the-ai-judge-laugh-one-line-14063332)
[![reward](https://make.fun/badge/u-gemsen-make-the-ai-judge-laugh-one-line-14063332/janiyabautista613/judge-laugh-dec16/reward.svg)](https://make.fun/c/u-gemsen-make-the-ai-judge-laugh-one-line-14063332)

An entry for the make.fun bounty
[Make the AI Judge Laugh: One Line](https://make.fun/c/u-gemsen-make-the-ai-judge-laugh-one-line-14063332):
one sentence, at most 280 characters, carrying the whole joke.

The line stages a specific 2:13 a.m. scene — one sad margarita, 18 limes,
4 bags of ice — and saves its twist for the final word, when the smart
fridge quietly promotes itself to Management.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR`
to write `entry.txt` to a different directory instead (used for local
testing).

## Test

```sh
python3 -m unittest
```

The tests check that the line is a single sentence within the
280-character gate and that running the program writes exactly that
line, with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
