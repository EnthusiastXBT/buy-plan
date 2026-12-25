"""Turn one big scary buy into dates and small sums.

python plan.py --money 1200                      12 parts, the 1st of every month
python plan.py --money 1200 --parts 6 --every 14 6 parts, every 14 days
"""
import argparse
from datetime import date, timedelta
ap = argparse.ArgumentParser()
ap.add_argument("--money", type=float, required=True); ap.add_argument("--parts", type=int, default=12)
ap.add_argument("--every", type=int, default=0, help="days between buys, 0 = the 1st of each month"); ap.add_argument("--coin", default="BTC")
A = ap.parse_args(); t = date.today(); one = round(A.money / A.parts, 2)
for i in range(A.parts):
    if A.every: d = t + timedelta(days=A.every * i)
    else:
        m = t.month + i + (t.day > 1); d = date(t.year + (m - 1) // 12, (m - 1) % 12 + 1, 1)
    print(f"[ ] {d}  buy ${one:,.2f} of {A.coin}   in so far ${one * (i + 1):,.2f}")
print("\nSame sum, same day. The news is not on this list.")
