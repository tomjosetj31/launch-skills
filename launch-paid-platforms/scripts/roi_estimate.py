#!/usr/bin/env python3
"""Estimate visits, signups, customers and cost per result for paid launch options.

Usage:
    python3 roi_estimate.py options.json --value-per-customer 120 --signup-to-customer 0.05

options.json: list of objects with
    name           (str)
    cost           (number, or a string such as "[get quote]")
    visits         number or [low, high]            -- OR --
    reach + click_rate   numbers or [low, high]     (visits = reach * click_rate)
    signup_rate    number or [low, high]            (visit -> signup)
    signup_to_customer, value_per_customer   optional per-option overrides

Every rate may be a single number or a [low, high] range. Output is a Markdown
table (paste into roi-estimates.md). Standard library only.
"""
import argparse
import json
import sys
from pathlib import Path


def rng(v, field, name):
    if v is None:
        raise ValueError(f"{name}: missing '{field}'")
    if isinstance(v, (int, float)):
        return float(v), float(v)
    if isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
        lo, hi = float(min(v)), float(max(v))
        return lo, hi
    raise ValueError(f"{name}: '{field}' must be a number or [low, high]")


def mul(a, b):
    return a[0] * b[0], a[1] * b[1]


def fmt_n(r):
    lo, hi = r
    f = (lambda x: f"{x:,.0f}") if hi >= 10 else (lambda x: f"{x:,.1f}")
    return f(lo) if abs(hi - lo) < 1e-9 else f"{f(lo)}–{f(hi)}"


def fmt_money(cost, r):
    """Cost per result: best case uses the high count, worst case the low count."""
    if cost is None:
        return "needs price"
    lo, hi = r
    if hi <= 0:
        return "∞"
    best = cost / hi
    worst = cost / lo if lo > 0 else float("inf")
    w = "∞" if worst == float("inf") else f"${worst:,.2f}"
    return f"${best:,.2f}" if abs(best - (worst if worst != float('inf') else -1)) < 1e-9 else f"${best:,.2f}–{w}"


def estimate(opt, default_s2c, default_value):
    name = opt.get("name", "?")
    cost = opt.get("cost")
    cost = float(cost) if isinstance(cost, (int, float)) else None
    if "visits" in opt:
        visits = rng(opt["visits"], "visits", name)
    else:
        visits = mul(rng(opt.get("reach"), "reach", name), rng(opt.get("click_rate"), "click_rate", name))
    signups = mul(visits, rng(opt.get("signup_rate"), "signup_rate", name))
    s2c = opt.get("signup_to_customer", default_s2c)
    value = opt.get("value_per_customer", default_value)
    customers = mul(signups, rng(s2c, "signup_to_customer", name)) if s2c is not None else None
    row = {"name": name, "cost": cost, "visits": visits, "signups": signups, "customers": customers}
    if customers is not None and value is not None:
        v = float(value)
        row["revenue"] = (customers[0] * v, customers[1] * v)
        if cost is not None:
            row["break_even_customers"] = cost / v if v else float("inf")
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("options")
    ap.add_argument("--value-per-customer", type=float, help="LTV or first-year value of one paying customer")
    ap.add_argument("--signup-to-customer", type=float, help="share of signups that become paying customers (0-1)")
    args = ap.parse_args()
    try:
        opts = json.loads(Path(args.options).read_text(encoding="utf-8"))
        if not isinstance(opts, list):
            raise ValueError("options.json must be a JSON list")
        rows = [estimate(o, args.signup_to_customer, args.value_per_customer) for o in opts]
    except (OSError, json.JSONDecodeError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

    has_cust = any(r["customers"] is not None for r in rows)
    has_rev = any("revenue" in r for r in rows)
    head = ["Option", "Cost", "Visits", "Signups", "$/signup"]
    if has_cust:
        head += ["Customers", "$/customer"]
    if has_rev:
        head += ["Revenue", "Break-even customers", "Verdict"]
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for r in rows:
        cells = [r["name"], f"${r['cost']:,.0f}" if r["cost"] is not None else "needs price",
                 fmt_n(r["visits"]), fmt_n(r["signups"]), fmt_money(r["cost"], r["signups"])]
        if has_cust:
            c = r["customers"]
            cells += [fmt_n(c) if c else "—", fmt_money(r["cost"], c) if c else "—"]
        if has_rev:
            if "revenue" in r:
                lo, hi = r["revenue"]
                cells.append(f"${lo:,.0f}–${hi:,.0f}" if abs(hi - lo) > 1e-9 else f"${lo:,.0f}")
                if r["cost"] is None:
                    cells += ["—", "needs price"]
                else:
                    be = r["break_even_customers"]
                    c = r["customers"]
                    verdict = ("pays back even in low case" if c[0] >= be else
                               "pays back only in high case" if c[1] >= be else
                               "loses money even in high case")
                    cells += [f"{be:,.1f}", verdict]
            else:
                cells += ["—", "—", "—"]
        print("| " + " | ".join(cells) + " |")
    print("\nRanges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).")
    if args.value_per_customer is None or args.signup_to_customer is None:
        print("Pass --value-per-customer and --signup-to-customer to see customers, revenue and break-even.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
