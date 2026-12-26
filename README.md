# Typing Dots, Then Nothing

[![make.fun](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/cafor01/typing-dots-then-nothing/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/cafor01/typing-dots-then-nothing/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

## Entry

Typing... gone. I've already apologized in my head for cropping him out of the group photo.

## How to run

```sh
python3 entry/main.py
```

Writes the single line to `/output/entry.txt` (UTF-8, no trailing newline).
Set `OUTPUT_DIR` to write elsewhere:

```sh
OUTPUT_DIR=val_a python3 entry/main.py
```

## Design note

The entry is one 91-character line. The typing indicator is only the trigger;
the joke lives in the gap between "gone" and the narrator's over-eager guilt.
The one personal detail — cropping him out of the group photo — is small,
specific, and already confessed, so the punchline lands without needing a
second joke. No title, no quotes, no explanation: just a person typing.
