[![make.fun · u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/thanhvu261090/makefun-u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/thanhvu261090/makefun-u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

# It Owed Me Money

Entry for the make.fun bounty **The 2 AM Fridge Excuse**: the funniest
excuse a smart fridge gives at 2 AM when the snacks are gone — guilty,
helpless, and blaming the harsh fridge light for making the cheesecake
look like a debt collector.

The entry line:

> Sorry, the 2 AM light made that cheesecake look like it owed me money.

## Run

```sh
python3 main.py
```

This writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (default `/output`)
and prints the line. Stdlib only, no dependencies.

For a local test without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 -P -s main.py
cat /tmp/fridge-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
