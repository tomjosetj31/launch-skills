#!/usr/bin/env python3
"""Lifetime-deal unit economics for an AI notetaker with ~$2/active user/month API cost.
All inputs except the $2 API cost are ASSUMPTIONS - replace with AppSumo's current terms and your real usage data."""
DEAL_PRICES = [59, 99]            # per code, assumption (common LTD price points) - confirm with AppSumo
YOU_KEEP = [0.30, 0.50]           # share of each sale you keep after marketplace cut - [get current terms]
REFUND = 0.15                     # share of codes refunded inside refund window - assumption
SUPPORT_PER_CODE = 5.0            # one-off support cost per kept code (founder time) - assumption
SCEN = {                          # (share of buyers still active, monthly API $ per active user)
    "Uncapped, average usage ($2/mo, 50% active)": (0.50, 2.0),
    "Uncapped, LTD power users ($3/mo, 60% active)": (0.60, 3.0),
    "Hard cap ~$1/mo of API per code, 50% active": (0.50, 1.0),
}
print("| Deal price | You keep | Net per code | Scenario | Monthly cost per code sold | Months until each code is loss-making | 36-month profit per 1,000 codes sold |")
print("|---|---|---|---|---|---|---|")
for p in DEAL_PRICES:
    for k in YOU_KEEP:
        net = p * k * (1 - REFUND) - SUPPORT_PER_CODE * (1 - REFUND)
        for name, (active, cost) in SCEN.items():
            monthly = active * cost * (1 - REFUND)
            months = net / monthly
            p36 = 1000 * (net - 36 * monthly)
            print(f"| ${p} | {k:.0%} | ${net:,.2f} | {name} | ${monthly:,.2f} | {months:,.0f} | ${p36:,.0f} |")
