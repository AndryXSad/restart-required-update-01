# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/AndryXSad/restart-required-update-01/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/AndryXSad/restart-required-update-01/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [make.fun bounty "Restart Required to Update: The Honest One-Line Popup"](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

`main.py` writes one line — the brutally honest "Restart Required to
Install Updates" popup that appears with 40 unsaved tabs open — to
`/output/entry.txt`:

> Restart required to install updates. Your 40 unsaved tabs will be restored afterwards. They won't. They never are. Restart now, or in 4 hours when we do it mid-sentence.

Run it:

```sh
python3 main.py
```

It writes to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set. Standard library only, no network, no secrets.
