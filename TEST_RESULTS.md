# Local check of the lateness entry

## What gets written

My neighbor's parrot learned to yell 'snooze' in my voice, and my alarm obeyed it four times.

That is 93 characters on a single line, well inside the 200-character
ceiling, encoded as UTF-8 with one trailing newline in the file.

## How it was run

```sh
python3 main.py /tmp/running-fix-test
```

Reading `/tmp/running-fix-test/entry.txt` back gives exactly the winning
line plus its newline: 94 bytes, one newline, nothing blank, no carriage
return. Before writing, `main.py` refuses an empty excuse, anything over
the character ceiling, and anything containing a line break. Called with
no argument it writes to `/output/entry.txt` instead.

## Where the line came from

`CANDIDATES.md` has the whole story: forty excuses scored on humor,
unexpectedness, and vividness, the top twelve played through all 66
pairings, and the parrot finished 11-0. The grandmother showing her
ceiling took second at 10-1, the phone-in-the-microwave swap third at
9-2. Three small upsets (seeds 8, 9, and 12 each stealing one pairing)
never threatened the top five, and a final head-to-head against seed 3 —
the most different strong line — left the winner standing, because the
swap reads built while the parrot reads lived.
