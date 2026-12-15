# Test results

All runs on Python 3, from the repository root.

## Run 1 — explicit output directory

Command:

```bash
python3 ~/workspace/makefun-running-late/main.py /tmp/late-test
cat /tmp/late-test/entry.txt
```

Output:

```
Wrote /tmp/late-test/entry.txt (93 chars)
My neighbor's parrot learned to yell 'snooze' in my voice, and my alarm obeyed it four times.
```

Checks:

- `entry.txt` exists in the requested folder: yes
- Content matches the intended line exactly: yes
- Line count (`wc -l`): 1
- Byte count (`wc -c`): 94 (93 characters + trailing newline)
- Under the 200-character limit: yes

Result: PASS

## Run 2 — after stricter validation

Validation was tightened to also reject leading/trailing whitespace
and require sentence-ending punctuation. Re-ran the same command;
output unchanged:

```
Wrote /tmp/late-test/entry.txt (93 chars)
My neighbor's parrot learned to yell 'snooze' in my voice, and my alarm obeyed it four times.
```

Result: PASS
