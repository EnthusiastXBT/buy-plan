# All at once, or in parts?

![4 pages: all at once or in parts](cover.png)

The oldest question in crypto, answered with every start day since 2017.

## The test

You need Python. Nothing else to install, no account, no key.

```
$ python test.py

BTC, 3,050 start days

buys       middle   worst  ended lower  lost over half  beat all at once
1            +37%    -83%          37%            9.1%
3            +28%    -64%          34%            5.4%               39%
6            +26%    -60%          35%            2.6%               39%
12           +24%    -59%          35%            1.3%               40%
52           +22%    -57%          34%            1.0%               40%
```

- **All at once** usually earns more: it won 60 times out of 100.
- **12 parts** almost never ruin you: 1 of 100 years lost more than half, not 9.

Other coins: `python test.py SOL`, `ETH`, `XRP`, `BNB`.

## Your plan

`python plan.py --money 1200` gives you dates and sums. Print it, stick it on the fridge.

```
$ python plan.py --money 1200

[ ] 2027-01-01  buy $100.00 of BTC   in so far $100.00
[ ] 2027-02-01  buy $100.00 of BTC   in so far $200.00
[ ] 2027-03-01  buy $100.00 of BTC   in so far $300.00
[ ] 2027-04-01  buy $100.00 of BTC   in so far $400.00
...
```

| You type | You get |
|---|---|
| `python plan.py --money 1200 --parts 6 --every 14` | 6 parts, every 14 days |
| `python plan.py --money 500 --coin ETH` | another coin |

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
