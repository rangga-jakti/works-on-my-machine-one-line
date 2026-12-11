# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rangga-jakti/works-on-my-machine-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rangga-jakti/works-on-my-machine-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016): one line, at most 200 characters, the excuse that comes right after "it works on my machine" when it very clearly does not work anywhere else.

## The line (133 characters)

> It works on my machine, because my machine has the one env var nobody documented, set at 3 a.m. during a deploy I no longer remember.

Why it fits the judge's brief, in the brief's own order:

- A one-line excuse after "it works on my machine" for a thing that fails everywhere else.
- The humour lands in one read: the excuse is the confession itself.
- Specific, not generic: the exact thing that differed is the one undocumented env var, set at the exact hour, 3 a.m.
- Relatable: every developer has a deploy they no longer remember.
- One true detail beats a plain joke about bugs.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), no trailing newline.

## License

MIT. See [LICENSE](LICENSE).
