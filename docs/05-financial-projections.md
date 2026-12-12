# 5. Financial projections

[← Back to README](../README.md)

> **A scenario, not a forecast.** Every number below follows from the assumptions in this table. Change them in [`scripts/make_charts.py`](../scripts/make_charts.py) and rerun it to update the charts and [`projection.json`](../assets/charts/projection.json).

## Assumptions

| Input | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|--:|--:|--:|--:|--:|
| Free users | 20,000 | 120,000 | 450,000 | 1,200,000 | 2,500,000 |
| Free → Pro conversion | 4.0% | 5.0% | 6.0% | 6.5% | 7.0% |
| Pro revenue per paying user | $60 | $60 | $60 | $60 | $60 |
| Mirrors sold | 200 | 1,500 | 5,000 | 10,000 | 15,000 |
| Mirror price | $549 | $549 | $549 | $549 | $549 |
| Brand Briefs sold | 50 | 600 | 3,000 | 9,000 | 20,000 |
| Brand Brief price | $149 | $149 | $149 | $149 | $149 |

## Result

![Revenue projection](../assets/charts/revenue-projection.svg)

| Year | Paying Pro | Pro revenue | Hardware revenue | Brand Briefs | **Total** |
|---|--:|--:|--:|--:|--:|
| 2027 | 800 | $48,000 | $109,800 | $7,450 | **$165,250** |
| 2028 | 6,000 | $360,000 | $823,500 | $89,400 | **$1,272,900** |
| 2029 | 27,000 | $1,620,000 | $2,745,000 | $447,000 | **$4,812,000** |
| 2030 | 78,000 | $4,680,000 | $5,490,000 | $1,341,000 | **$11,511,000** |
| 2031 | 175,000 | $10,500,000 | $8,235,000 | $2,980,000 | **$21,715,000** |

## Reading it honestly

- Hardware revenue is **gross revenue**. At the target 35% margin, $8.2M of mirror sales in 2031 leaves about $2.9M gross profit. Software margin is much higher.
- By 2031, software (Pro + Brand Briefs) makes up 62% of revenue. This is deliberate, given what happened to hardware-first mirrors.
- The biggest risks are the free-user growth curve and the conversion rate. Both are tested in the pilot before any hardware batch is ordered.
- No costs, funding or valuation are modelled yet. That comes after the pilot.
