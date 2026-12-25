"""All at once or in parts? Every start day in the file, one year later. Real daily closes, no fees.

python test.py          Bitcoin
python test.py SOL      another coin in the prices folder
"""
import csv, sys
from statistics import median
coin = (sys.argv[1] if len(sys.argv) > 1 else "btc").lower()
C = [float(r["close"]) for r in csv.DictReader(open(f"prices/{coin}.csv", encoding="utf-8"))]
def after_a_year(i, parts):                       # equal sums, spread over the year, counted on day 365
    step = 365 / parts
    return sum(C[i + 365] / C[i + round(k * step)] for k in range(parts)) / parts - 1
days = range(len(C) - 365)
once = [after_a_year(i, 1) for i in days]
print(f"{coin.upper()}, {len(once):,} start days\n\n{'buys':<8}{'middle':>9}{'worst':>8}{'ended lower':>13}{'lost over half':>16}{'beat all at once':>18}")
for n in (1, 3, 6, 12, 52):
    r = [after_a_year(i, n) for i in days]
    print(f"{n:<8}{median(r):>+9.0%}{min(r):>8.0%}{sum(x < 0 for x in r) / len(r):>13.0%}{sum(x < -.5 for x in r) / len(r):>16.1%}" + (f"{sum(a > b for a, b in zip(r, once)) / len(r):>18.0%}" if n > 1 else ""))
