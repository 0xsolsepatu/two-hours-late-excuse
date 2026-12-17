# Two Hours Late, One Perfect Excuse

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/0xsolsepatu/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/0xsolsepatu/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A tiny deterministic program for the make.fun bounty
"Two Hours Late, One Perfect Excuse": one believable but ridiculous
text to the boss after oversleeping, 25 words max.

## How it works

`main.py` writes a single fixed message to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not
writable). The joke is the hostage negotiation: half-asleep, the
sender bargained with the snooze button and surrendered two hours
— the groggy logic anyone who has overslept recognises, dressed
as a flustered text a real worker would actually send.

The message is 22 words and under the 180-character gate. No
network, no input, no randomness: byte-identical output every run.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
