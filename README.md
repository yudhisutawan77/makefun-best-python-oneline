# Best One Line of Python — Roman Numerals in One Line

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/yudhisutawan77/makefun-best-python-oneline/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/yudhisutawan77/makefun-best-python-oneline/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on [make.fun](https://make.fun).

## The line (162 characters)

```python
print(sum((d:={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000})[c]*(1 if i==len(s)-1 or d[s[i+1]]<=d[c] else -1) for s in ['MMXXVI'] for i,c in enumerate(s)))
```

```
$ python3 -c "<the line above>"
2026
```

## Why this line

A complete Roman-numeral parser in a single expression — no helper
function, no loop statement, no `datetime` shortcut. The trick is the
subtractive rule folded into one generator: each numeral is added, unless
the next numeral is larger, in which case it is subtracted. The value
table is bound once with a walrus (`d:=...`) inside the comprehension,
and the input rides along as a one-item loop (`for s in ['MMXXVI']`).

It is not a party trick on a fixed number: swap the input and it still
parses — `MCMXCIV` → `1994`, `XLII` → `42`, `CDXLIV` → `444`.

## Running it

```sh
python3 main.py        # writes the line to /output/entry.txt
```

`main.py` resolves its output as `ENTRY_OUT` (file or directory) →
`MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → the working directory.

## License

MIT — see [LICENSE](LICENSE).
