# Analysis write-up

Full write-up of the ExerciseMinder marketing simulation: results by year,
campaign effectiveness, channel effectiveness and how the methods guided
decisions. Chart images are in `../charts`, the underlying numbers in `../data`.

## Simulation results, years 1 to 6
The simulation started at 2,000,000 customers with up to $10M of marketing budget a year. My main goal was an average ROMI of at least 2 across all six years, while still growing the customer base. Each year I did three things. I ran A/B tests on the available campaigns, I ran regressions on the weekly data, and I launched only the campaigns that tested well, spending less than the full $10M when the extra money would not pay for itself. The table summarizes the run.

| Year | Campaigns launched                                       | Spend   | New customers | Exiting customers | End customers | ROMI |
|------|----------------------------------------------------------|---------|---------------|-------------------|---------------|------|
| 1    | Discount $5.0M; Remarketing to Website Visitors $5.0M  | $10.0M | 454,534       | 83,267            | 2,371,267     | 1.42 |
| 2    | Discount $5.0M; Promote Social Media Features $2.0M    | $7.0M  | 441,419       | 107,093           | 2,705,594     | 2.01 |
| 3    | Discount $4.0M; Message Customers $3.5M                | $7.5M  | 492,194       | 94,602            | 3,103,186     | 2.27 |
| 4    | Message Customers with Tips and Ideas $3.3M             | $3.3M  | 366,945       | 115,298           | 3,354,833     | 2.95 |
| 5    | Sign up a Friend $3.0M                                  | $3.0M  | 378,531       | 151,280           | 3,582,084     | 2.83 |
| 6    | Sign up a Friend $5.0M; It's Easy to Get Started $3.3M | $8.3M  | 514,878       | 141,150           | 3,955,813     | 1.59 |

Total revenue $900,894,499, average ROI 2.1:1, simple average of the six yearly ROMIs is 2.18, and 3,955,813 customers at the end, which is +98% on the 2.0M start. Year 1 was done before the restart and is shown for context. Total marketing spend over six years was $39.1M, well under the $60M maximum.

Against the targets, the average ROMI of about 2.1 meets my goal of 2, and ROMI was above 2.5 in Years 4 and 5. The installed base grew by 98%, so the +200% target was not reached. I chose return over growth. The best campaigns were not available every year, and the extra spending in Year 6 earned a much lower return, as the final section explains.

### Year 2

Launched Discount ($5.0M) and Promote Social Media Features ($2.0M). The other two campaigns, Remarketing and Bike to Work, tested too low to use.

Customers: 2,371,267 to 2,705,594. ROMI 2.01.

### Year 3

Launched Discount ($4.0M) and Message Customers ($3.5M). 10,000 Steps and Emphasize Benefits of Healthy Lifestyle tested below 1.5 and were left out.

Customers: 2,705,594 to 3,103,186. ROMI 2.27.

### Year 4

Discount was no longer available. Only Message Customers with Tips and Ideas tested above 2, so I launched it alone with $3.3M, about the size of the test, and kept the other $6.7M unspent.

Customers: 3,103,186 to 3,354,833. ROMI 2.95.

### Year 5

Only Sign up a Friend tested above 2, so I launched it alone with $3.0M.

Customers: 3,354,833 to 3,582,084. ROMI 2.83.

### Year 6

Final year. My ROMI average was already 2.3, so I could accept a lower return in Year 6 to add customers. I launched Sign up a Friend ($5.0M) and It's Easy to Get Started ($3.3M), the two campaigns that tested above 0.5.

Customers: 3,582,084 to 3,955,813 (final). ROMI 1.59.

## Which campaigns are effective for acquisition and which for retention?

I judged each campaign by its A/B test. A new customer is worth about $74.50 in first-year gross margin, and a retained customer is worth about $47.50. I turned the test results into an estimated ROMI by comparing that margin with the test spend. The estimated test ROMIs by year are below.

| Campaign                                         | Y2   | Y3   | Y4    | Y5   | Y6   |
|--------------------------------------------------|------|------|-------|------|------|
| New Member Price Discount                        | 3.0  | 3.7  | gone  | gone | gone |
| Message Customers with Tips and Ideas            | n/a  | 3.2  | 2.7   | n/a  | n/a  |
| Sign up a Friend                                 | n/a  | n/a  | n/a   | 2.5  | 2.0  |
| Promote Social Media Features                    | 1.5  | n/a  | n/a   | n/a  | n/a  |
| 10,000 Steps per Day Challenge                   | n/a  | 1.1  | 0.7   | n/a  | n/a  |
| It's Easy to Get Started                         | n/a  | n/a  | n/a   | 1.0  | 0.8  |
| Remarketing to Website Visitors                  | 0.5  | n/a  | n/a   | n/a  | n/a  |
| Reach out to Non-Exercisers                      | n/a  | n/a  | n/a   | 0.35 | 0.2  |
| Features Appealing to Fitness-oriented Customers | n/a  | n/a  | n/a   | 0.3  | n/a  |
| Emphasize Benefits of Healthy Lifestyle          | n/a  | -0.2 | -0.35 | n/a  | n/a  |
| Find Nearby Friends                              | n/a  | n/a  | n/a   | -0.6 | n/a  |
| Bike to Work                                     | -0.5 | n/a  | n/a   | n/a  | n/a  |

n/a means the campaign was not available or was not tested that year. These are my own estimates from the A/B test results, not a figure the simulation reports.

### Acquisition campaigns

New Member Price Discount was the strongest acquisition campaign. In Year 2 the test showed 131,397 new customers and only 2,065 retained, so it works almost entirely by bringing in new people, and it was my main launch in Years 2 and 3. It disappeared from the list after Year 3.

Sign up a Friend was the best acquirer once Discount was gone, and it is described as a short-term boost that fades. The tests agree. In Year 5 it brought about 44,600 new customers for each $1M of test spend, and in Year 6 about 36,600, a drop of 18%, and its test ROMI fell from 2.5 to 2.0.

It's Easy to Get Started and Reach out to Non-Exercisers were weak. Easy to Get Started was still worth using in Year 6, when I accepted a lower return to add customers. Non-Exercisers never paid back well enough to use.

Remarketing to Website Visitors tested at about 0.5. It only reaches people who already visited the site, and I used it in Year 1 at $5M, which likely helped keep Year 1 ROMI to 1.42.

### Retention campaigns

Message Customers with Tips and Ideas was the most valuable campaign overall. It works through Email and Facebook only, so I split it 50/50 between the two. The Year 4 test gave 25,950 retained customers and 146,445 new customers, for a test ROMI near 2.7. The real launch in Year 4 returned 2.95 and avoided about 39,900 customer exits.

Promote Social Media Features tested at about 1.5, with 78,072 new and 7,136 retained customers. It helped as a smaller second campaign in Year 2.

Features Appealing to Fitness-oriented Customers and Find Nearby Friends are retention campaigns, and they did produce retained customers. But the cost per retained customer was too high, with test ROMIs of about 0.3 and −0.6, so I did not launch them.

10,000 Steps and Emphasize Benefits of Healthy Lifestyle were weak at both jobs and tested at 1.1 or lower.

Retention clearly mattered. About 4% of customers left each year, and a retained customer is worth about $47.50. In Year 4 marketing prevented about 39,900 exits and in Year 6 about 38,000, which made up a large part of the margin earned from marketing.

## Which media channels are more effective, and how do channels affect each other?

I used the Detail tab regressions each year. They estimate how many new customers each extra dollar on a channel brings, in the weekly data. These are the new customers per dollar from the simulation's Detail tab:

| Channel          | Year 1 | Year 2 | Year 3 | Year 4   | Year 5 |
|------------------|--------|--------|--------|----------|--------|
| Email            | 0.01   | 0.02   | 0.01   | 0.05     | 0.03   |
| Facebook         | 0.02   | 0.03   | -0.01  | 0.02     | 0.02   |
| Television       | 0.03   | 0.00   | -0.02  | not used | 0.09   |
| Branded Search   | 0.02   | 0.01   | 0.36   | not used | 0.05   |
| Unbranded Search | 0.01   | 0.02   | 0.08   | not used | 0.04   |

No channel is always best. The ranking changed every year. Part of the reason is that regression results depend on how much was spent. In Year 3 the Branded Search number of 0.36 came from only about $0.2M of spend, and in Year 5 Television's 0.09 came from only about $0.3M. I treated those numbers as unreliable and did not put big budgets behind them.

Email and Facebook were steady. They had the highest click-through rates in Year 6, and in Year 4, when only these two were used, Email produced about 0.05 new customers per dollar. They also work best for retention messages. But returns drop when too much is spent on them. In Year 3 I put about $2.95M on each, and that year's ROMI of 2.27 was well below the 3.5 the tests suggested.

Channels interact. Television and Branded Search move together. Regressing Branded Search impressions on Television impressions gave a slope of 0.88 in Year 1 (R² 0.69), 0.33 in Year 2 (R² 0.76) and 0.38 in Year 3 (R² 0.78). So each TV impression produced between a third and nearly one extra Branded Search impression, and part of the Branded Search results should be credited to Television. This is why I kept Television in the acquisition mixes at 10 to 25% even though its own coefficient was small.

Search catches demand that other channels create. People who see a TV ad or a Facebook post often then search for the brand. For that reason I kept Branded Search at about 10% of each acquisition mix and put more into Unbranded Search, which reaches new people, instead of paying for Branded Search alone.

Website visits are a weak signal. In Year 6 there were 286,115 website visits but 514,878 new customers, and Television gets few clicks while still helping through the search effect. Judging channels by visits alone would undervalue Television and Email.

## How did intuition, analytics (regression) and A/B testing guide your decisions?

Intuition came first and set the rules. With $74.50 for a new customer and $47.50 for a retained one, I knew roughly what ROMI a campaign would earn before testing it, and I set a simple rule: launch only campaigns that test above about 2. Intuition also told me that spending less could be better, which I checked against the results. In Years 4 and 5 I spent only about $3M and earned ROMIs of 2.95 and 2.83, far above the 1.42 of Year 1, when I spent the full $10M.

A/B testing was the main decision tool. Each year I tested every available campaign once, turned the new and retained customers into an estimated ROMI, ranked them, and launched only the top ones. It also corrected my intuition. Remarketing looked sensible in Year 1, but the test showed about 0.5, and Discount tested at 3.0 and 3.7, so I put most of the budget there.

Regression explained why results behaved the way they did, and it guided the channel split of each launch. It showed that Email and Facebook were reliable, that Television worked through Branded Search, and that website visits were a poor guide. It was also noisy, with coefficients that jumped from year to year, so I used it for the channel mix and not for choosing campaigns.

Where the three disagreed, test results won. A/B test results are measured on the real campaign, but they are small samples, scaled up to launch size. Launching far above the test size cost me: in Year 3 I launched at about 1.4 to 1.6 times the test spend, and ROMI came in at 2.27 against about 3.5 for the tests. Later I launched near the test size (Year 4) or only moderately above it (Year 5), and ROMI matched or beat the test.

The trade-off between growth and return. In Year 6 I spent $5.3M more than in Year 5 and gained 136,000 more new customers, but the extra spend earned a marginal ROMI of only about 0.9 ($10.0M more gross margin on $5.3M more spend). That is acceptable once the average ROMI is safely above 2, but it shows why the +200% growth target and a high ROMI conflict. The best campaigns were gone or fading, so growth beyond +98% would have needed a much lower return.

In short, A/B tests chose the campaigns, regressions shaped the channel mix, and intuition about unit economics kept the whole plan honest. If I did it again, I would size launches closer to the test size from the beginning, test more than one channel mix for the best campaign, and keep a few weak campaigns out of the plan completely.
