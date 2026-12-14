# ExerciseMinder Marketing Mix Simulation

A six-year run of a digital marketing simulation in which I act as CMO of
ExerciseMinder, a fitness app. The goals: grow the installed base and keep
return on marketing investment (ROMI) at or above 2.5, using campaign A/B
tests, weekly channel regressions and unit economics to decide what to launch
each year.

![Customers and ROMI by year](charts/customers_and_romi.png)

## Results
| | |
|---|---|
| Customers | 2.0M to 3.96M (+98%) |
| Marketing spend over six years | $39.1M of a $60M maximum |
| Total revenue | $900.9M |
| Average ROMI | about 2.1 (simple average of yearly ROMI: 2.18) |
| Years at or above 2.5 ROMI | Years 4 and 5 (2.95 and 2.83) |

I chose return over growth, so the +200% customer target was not reached.
Spending the full budget in Year 1 returned 1.42, while launching only
campaigns that tested well in Years 4 and 5 returned about 2.9 on roughly $3M
a year.

## Main takeaways
- **A/B tests chose the campaigns.** A simple rule: launch only campaigns
  that test above about 2 estimated ROMI. Price discounts and "Message
  Customers with Tips and Ideas" were the strongest.
- **Regression shaped the channel mix.** Email and Facebook were reliable,
  Television worked partly through Branded Search (slopes of 0.33 to 0.88),
  and website visits were a poor guide.
- **Launch close to test size.** Launching at 1.4 to 1.6 times the test
  spend in Year 3 gave a ROMI of 2.27 against about 3.5 from the tests.
- **Growth and return conflict.** In Year 6, $5.3M of extra spend added
  136,000 customers but earned a marginal ROMI of about 0.9.

![Campaign test results](charts/campaign_test_romi.png)
![Channel coefficients](charts/channel_coefficients.png)

## Repository contents
- `docs/analysis.md` full write-up: results by year, campaign and channel effectiveness, and decision approach
- `data/` yearly results, estimated campaign test ROMI, channel regression coefficients (CSV)
- `charts/` figures used above
- `src/make_charts.py` rebuilds the charts from `data/`

## Run it
    pip install pandas matplotlib
    python src/make_charts.py

## Notes
- Campaign test ROMIs are my own estimates from the simulation's A/B test
  output and unit economics ($74.50 gross margin per new customer, $47.50
  per retained customer). They are not figures reported by the simulation.
- Channel coefficients come from the simulation's weekly regressions and are
  noisy, especially where spend on a channel was small.
- Year 1 was played before a restart and is shown for context.
