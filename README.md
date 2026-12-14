# The Funniest One-Line Excuse for Being Late

A one-line excuse for being late, written in the voice of a text you'd
actually send a friend or partner: a small, believable domestic delay
with a dry, self-aware twist.

## The line

> 10 min late, sorry — toddler hid my keys in the toilet. Needed a sec to respect the strategy before fishing them out barehanded.

128 characters (limit: 140).

## What it does

`main.py` (Python standard library only) writes the line to
`/output/entry.txt`, falling back to `./entry.txt` if `/output` is not
writable, then prints the line and its character count.

## How to run

```bash
python3 main.py
```
