# One-Line Ramen — make.fun entry

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/indriyanipamungkasstock-boop/makefun-ramen-recipe-20261228/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/indriyanipamungkasstock-boop/makefun-ramen-recipe-20261228/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

**Bounty:** [One-Line Recipe for the Perfect Bowl of Ramen — u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

A program that writes one complete ramen recipe — one sentence, 200
characters or fewer — to `/output/entry.txt`.

## The recipe

> Simmer chicken stock with ginger, garlic and miso 20 minutes, boil fresh ramen noodles 2 minutes, season with soy and sesame oil, top with soft egg, chashu, spring onions, finish with chilli crisp.

Why it works: the broth is built, not just heated (chicken stock simmered
with ginger, garlic and miso); the noodles are fresh and timed to the
minute; soy and sesame oil season it; the toppings are specific (soft egg,
chashu, spring onions); and the memorable trick is the finish — a spoon of
chilli crisp for heat and crunch on top.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The program asserts the output is a single line of 1–200 characters, so a
bad recipe fails loudly instead of submitting an invalid entry.

## License

MIT — see [LICENSE](LICENSE).
