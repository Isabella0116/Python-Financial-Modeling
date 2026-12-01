import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Settlement date
settle = pd.Timestamp("2019-05-31")

# Sample Treasury bonds data (clean price per 100 face value)
bonds = pd.DataFrame([
    ("18附息国债26", "2019-11-22", 0.0241, 0, 101.2084, (1,)),
    ("15附息国债11", "2020-05-28", 0.0310, 1, 100.4286, (2,)),
    ("05国债12", "2020-11-15", 0.0365, 2, 101.4676, (1, 2, 3)),
    ("11附息国债15", "2021-06-16", 0.0399, 2, 104.2448, (1, 1, 2, 3, 4)),
    ("11附息国债24", "2021-11-17", 0.0357, 2, 101.8695, (1, 2, 3, 4, 5)),
    ("12附息国债09", "2022-05-24", 0.0336, 2, 101.3112, (1, 2, 3, 4, 5, 6)),
], columns=["简称", "到期日", "票息率", "年付息次数", "净价", "利率序号"])

bonds["到期日"] = pd.to_datetime(bonds["到期日"])
GRID = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0])

def cashflows(row, settle):
    """Generate remaining cash flows after settlement date."""
    maturity, freq, coupon = row["到期日"], row["年付息次数"], row["票息率"]
    if freq == 0:  # Zero-coupon style (bullet)
        dates, amounts = [maturity], [100.0 * (1 + coupon)]
    else:
        dates, d = [], maturity
        while d > settle:
            dates.append(d)
            d -= pd.DateOffset(months=12 // freq)
        dates.sort()
        c = 100.0 * coupon / freq
        amounts = [c] * (len(dates) - 1) + [100.0 + c]
    ts = [(d - settle).days / 365.0 for d in dates]
    return dates, amounts, ts, list(row["利率序号"])

# Bootstrap zero rates (to be completed with full recursive calculation)
print("Data loaded successfully. Ready for bootstrapping.")
print(bonds[["简称", "到期日", "票息率", "净价"]])
