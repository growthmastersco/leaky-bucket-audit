"""Leaky Bucket Audit: simplified loss estimate.

This is not the online audit. Each item here has one potential that you supply.
The page at https://growthmastersco.com/audit uses a range per question and shows
Conservative (low end of each range) and Mid (midpoint). A number from this script
will not match those two results.

Method as described on https://growthmastersco.com/audit ("How we calculate your losses").
Revenue = traffic x site conversion x lead-to-sale close rate x average order x repeat purchases.

For each of the 24 checklist items you give a gap: the share of points missed, from 0 (fully fine) to 1 (fully missing).
effect = potential x gap. The per-question potentials are working assumptions of the online audit and are
NOT part of this open version, so you pass your own potentials here.

Inside one multiplier: the largest effect counts in full, every other effect counts at half.
Each multiplier growth is capped: traffic 50%, site conversion 100%, close rate 100%,
average order 50%, repeat sales 50%, efficiency 30%.
Potential revenue = current revenue x product of (1 + growth) over the six multipliers.
Monthly loss = potential revenue - current revenue.

This is an order-of-magnitude estimate for a conversation, not a forecast.
Interactive version: https://growthmastersco.com/audit
"""
import json, sys

CAPS = {"traffic": .5, "site conversion": 1.0, "lead-to-sale close rate": 1.0,
        "average order": .5, "repeat purchases": .5, "efficiency": .3}

def estimate(current_revenue, items):
    by_mult = {}
    for it in items:
        by_mult.setdefault(it["multiplier"], []).append(it["potential"] * it["gap"])
    growth = {}
    for m, eff in by_mult.items():
        eff.sort(reverse=True)
        g = eff[0] + 0.5 * sum(eff[1:]) if eff else 0
        growth[m] = min(g, CAPS[m])
    potential = current_revenue
    for m in CAPS:
        potential *= 1 + growth.get(m, 0)
    loss = potential - current_revenue
    return {"growth_by_multiplier": growth, "potential_revenue": potential,
            "loss_month": loss, "loss_year": loss * 12, "loss_5_years": loss * 60}

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    print(json.dumps(estimate(data["current_monthly_revenue"], data["items"]), indent=2))
