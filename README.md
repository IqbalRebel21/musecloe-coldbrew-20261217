# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/IqbalRebel21/musecloe-coldbrew-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/IqbalRebel21/musecloe-coldbrew-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A program that writes one home cold brew concentrate recipe (at most 180
characters) to `/output/entry.txt`: exact grams of coffee and water, a grind
cue, steep time, dilution ratio, and one pro secret that keeps the cup free
of bitterness.

Run it with:

```sh
python3 main.py
```

`main.py` documents the full selection process: 16 candidate recipes scored
against the judge's criteria in order (completeness, ratio precision,
repeatability, flavor balance / bitterness secret, clarity), pairwise
elimination, and a final polish of the four finalists before writing the
winning entry. It self-checks the 1-180 character gate before writing.

## License

MIT — see [LICENSE](LICENSE).
