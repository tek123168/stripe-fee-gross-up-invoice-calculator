#!/usr/bin/env python3
"""Exact Stripe card reverse gross-up and $5-capped US ACH math."""
import sys

def gross_up_us_card(target_net: float, pct: float = 0.029, fixed: float = 0.30) -> tuple[float, float]:
    gross = round((target_net + fixed) / (1.0 - pct), 2)
    fee = round(gross - target_net, 2)
    return gross, fee

def gross_up_us_ach(target_net: float, pct: float = 0.008, cap: float = 5.00) -> tuple[float, float]:
    uncapped = target_net / (1.0 - pct)
    if uncapped * pct >= cap:
        return round(target_net + cap, 2), cap
    gross = round(uncapped, 2)
    return gross, round(gross - target_net, 2)

if __name__ == "__main__":
    net = float(sys.argv[1]) if len(sys.argv) > 1 else 1500.0
    cg, cf = gross_up_us_card(net)
    ag, af = gross_up_us_ach(net)
    print(f"Target Net: ${net:,.2f}")
    print(f"  US Card (2.9% + $0.30): Charge ${cg:,.2f} (Fee ${cf:,.2f})")
    print(f"  US ACH  (0.8%, $5 cap): Charge ${ag:,.2f} (Fee ${af:,.2f})")
    print(f"  ACH Savings:            ${cf - af:,.2f}")
