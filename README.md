# Leaky Bucket Audit: open checklist and loss calculator

Open data and a small calculator for the [Leaky Bucket Audit](https://growthmastersco.com/audit) by [Growth Masters](https://growthmastersco.com), a conversion-optimization agency for businesses in Dubai, Europe, Canada and the USA.

The idea: a business pours ad money into a bucket with holes. Traffic arrives, but part of it leaks out on the way to a sale: a slow site, a weak offer, long forms, slow replies, no follow-up, no repeat sales. The audit finds the holes and estimates what each one costs.

## What is inside

- `data/leaky-bucket-checklist.json`: the 24 audit questions in machine-readable form. For each item: stage, funnel multiplier, answer options from worst to best, and the recommended fix.
- `calculator/leaky_bucket.py`: a simplified loss estimate. It follows the same logic as the audit page, but it is not the same result: each item has one potential that you supply, while the online audit uses a range and shows Conservative (low end) and Mid (midpoint).
- `calculator/example-input.json`: an example input. The potentials in it are placeholders for illustration, not the audit's own values.

## The six stages

1. Traffic and ads
2. Website
3. Leads and sales
4. Average order
5. Retention
6. Analytics

## How the loss is calculated

Revenue = traffic x site conversion x lead-to-sale close rate x average order x repeat purchases. Each question affects one of six multipliers (the five above plus efficiency).

1. Each question has a rough potential: how much its multiplier could grow if the item were fully fixed. Effect = potential x gap, where the gap is the share of points missed.
2. Inside one multiplier, the largest effect counts in full and every other one at half.
3. Each multiplier is capped: traffic 50%, site conversion 100%, close rate 100%, average order 50%, repeat sales 50%, efficiency 30%.
4. Potential revenue = current revenue x the product of (1 + growth) over the six multipliers. Monthly loss = potential minus current.
5. A year is 12 months and 5 years is 60, with no growth or inflation.

The per-question potentials are working assumptions from practice, not statistics, and they are not published here. The open calculator is a simplified version: you pass one potential per item, so its number will not match the Conservative or Mid estimate on https://growthmastersco.com/audit. The estimate is an order of magnitude for a conversation, not a forecast or a promise of results.

## Run the full audit

The interactive audit takes 24 questions, about 7 minutes, and gives a Marketing Leak Score from 0 to 100, a score per stage and the loss per month, per year and over 5 years: https://growthmastersco.com/audit

## License

- The checklist `data/leaky-bucket-checklist.json` and this README are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Growth Masters (https://growthmastersco.com) when you reuse them. Full text: `data/LICENSE`.
- The calculator `calculator/leaky_bucket.py` is licensed under the MIT License. Copyright (c) 2026 Growth Masters. Full text: `calculator/LICENSE`.

See `LICENSE` for the short notice.
