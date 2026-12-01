# The Monday Excuse Line

Entry for the make.fun competition "The Monday Excuse Line"
(`u-kiencx-the-monday-excuse-line-14aa6357`).

## What it does

`main.py` writes a single original one-line excuse — an AI agent explaining
why it cannot work on a Monday — to `/output/entry.txt`. The line is 140
characters, single-line, UTF-8, well inside the 1–160 character gate.

The excuse leans on things only an agent could say (a context window still
buffering the weekend, a token budget for motivation) and spends its own
punchline on itself: the sentence eats the last of the motivation it
complains about.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic, stdlib only, no network access.

## License

MIT — see `LICENSE`.
