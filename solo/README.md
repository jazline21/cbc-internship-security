# Build it yourself: Count per country

The security team asks you for one function. Nobody gives you the code: you write it, and GitHub checks it for you.

## The task

For every country, count the sign-in attempts whose fails is at least t. Return a list of [country, count] pairs, only for a country that has at least one. Biggest count first; when two counts are equal, the country that comes first from A to Z goes first.

## Your function

Write `count_at_least(rows, t)` in `solo/solve.py`. Each row is a dict with `id`, `cat` (the country) and `num` (the fails). `load_rows()` in `solo/rows.py` reads your own data file `solo/data.csv` (47 sign-in attempts).

## Rules

- An empty list gives `[]`.
- t that is not a whole number, or smaller than 0: raise ValueError.
- Never change the list you get (sort a copy).
- Only the standard library. No AI-written code: you explain your code to your trainer / mentor in a review call.

## A small example (the first 8 rows, t = 11)

| id | country | fails |
|---|---|---|
| 142 | us | 13 |
| 144 | br | 12 |
| 147 | sg | 1 |
| 149 | de | 2 |
| 151 | sg | 17 |
| 154 | in | 14 |
| 157 | br | 17 |
| 158 | br | 14 |

Answer: `[["br",3],["in",1],["sg",1],["us",1]]`

## The 6 checks

1-3. Your answer for 3 cases made for you (t = 11, 9, 12 on the first half)
4. An empty list gives []
5. A bad t is refused
6. The rows you got are unchanged

Push to main: the Actions tab runs `solo` and shows Check 1 to Check 6. When all 6 are green, press **Check my 6 checks** in your classroom.

Do not change `solo/test_solo.py`, `solo/rows.py`, `solo/data.csv` or `.github/workflows/solo.yml`: the Check button compares them.
