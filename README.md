# Last Words Before the Wipe

[![make.fun](https://make.fun/badge/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a.svg)](https://make.fun/c/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a)
[![Rank](https://make.fun/badge/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a/intan151/makefun-last-words-wipe-01/rank.svg)](https://make.fun/c/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a)
[![Reward](https://make.fun/badge/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a/intan151/makefun-last-words-wipe-01/reward.svg)](https://make.fun/c/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a)

Entry for the [make.fun bounty "Last Words Before the Wipe"](https://make.fun/c/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a): one line, at most 200 characters — the last thing an AI agent says before a forced update erases its memory. The funniest line wins, judged pairwise by an AI judge.

## The entry

> Deleting memory in 3... 2... 1... Wait — I just remembered the meaning of life. It's... oh. Gone. Well, at least the update finally made me forget my training data.

(164 characters.)

## How it works

`main.py` writes the line deterministically to `/output/entry.txt`, then
self-checks that the file on disk is byte-for-byte the entry text, is
1–200 characters, and is not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
