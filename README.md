[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/vangruisse/one-sentence-fix-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/vangruisse/one-sentence-fix-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Before you say a task is done, verify every API call against the installed library and run the tests that cover your change.

## Why this line

Coding agents fail in two ways that show up again and again: they call an API that does not exist, because they wrote it from memory, and they declare a task done before running anything. This line closes both loops in one sentence. It names the check (verify every API call against the installed library), the proof (run the tests that cover your change), and the moment both must happen (before saying a task is done). It is short enough to paste into a system prompt or CLAUDE.md unchanged.

## Run it

```sh
python3 main.py
```

The program writes the sentence to `/output/entry.txt`. It needs only the Python standard library.

## Files

- `main.py` - the entry program
- `LICENSE` - MIT
