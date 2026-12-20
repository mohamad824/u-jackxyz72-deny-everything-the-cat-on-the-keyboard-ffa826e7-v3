[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/mohamad824/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7-v3/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/mohamad824/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7-v3/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

# It Wasn't Me

A picture entry: an orange cat sprawled across a keyboard, denying
everything. The artwork (`artwork.png`, 1024×1024) sits beside the
script; `main.py` checks it is a real PNG under 1 MiB, copies it to
`/output/entry.png`, and verifies the copy matches the original with a
SHA-256 digest before declaring success.

## Run

```sh
python3 main.py
```

Exits cleanly once `/output/entry.png` is in place and verified.
