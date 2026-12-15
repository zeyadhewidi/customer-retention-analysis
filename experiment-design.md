# The experiment I would run

This is a design, not a result. I did not run it, I could not run it, and the data I have cannot
tell anyone how big the effect would be. What the data can do is fix the baseline, show how much
room each touchpoint actually has, and say how many customers it takes to see a change. That is
what this document does.

Every number below is either measured from the Olist data or is arithmetic on a measured number.
Where a number is an assumption, it is labelled as one.

## What is being tested

The recommendation has two touchpoints:

1. **One message at day 7 after first delivery** (window day 5 to 10), sent only to customers who
   have not placed a second order.
2. **A second-item prompt at checkout**, for customers who start another checkout before their
   first parcel arrives.

They are tested as one program, because that is what a team would ship, and because separately
neither one is big enough to move the headline number.

## Why the design is shaped the way it is

The base rate is small and it caps everything. Of the 73,374 customers whose first order was
delivered on or before 3 June 2018, 1,755 placed a second order within 90 days of that delivery:
**2.39%**. That is the number the experiment has to move.

Where those 1,755 come from decides what each touchpoint can reach:

| When the second order came | Customers | Share of eligible customers | Share of the 1,755 |
|---|---|---|---|
| On or before the first delivery day | 970 | 1.32% | 55.3% |
| 1 to 90 days after delivery | 785 | 1.07% | 44.7% |
| **All 90-day repeaters** | **1,755** | **2.39%** | **100%** |

The day-7 message can only reach the second row: customers who have not ordered again by day 7.
The checkout prompt can only reach the first row.

So even a very good result on one touchpoint is small on the headline. A 30% lift on the
post-delivery group alone is +0.32 percentage points, which is a 13% relative move on 2.39%. A 30%
lift on the pre-delivery group alone is +0.40 points. Only the two together can plausibly produce
a change worth shipping, and that is why the primary test is the program and not one message.

That is also why the design is measured on everyone who enters the test, not only on the people
who opened the message. The message's open rate is not the outcome; the repeat rate is.

## The design

| | |
|---|---|
| Unit of randomisation | Customer (`customer_unique_id`), assigned at first delivery |
| Arms | 50% control, 50% program |
| Control | Business as usual. Today that means no message at all, so the control is a clean holdout rather than a comparison against an existing campaign |
| Assignment | Hash of the customer id, blocked by calendar week, stratified on first-order category and customer state |
| Eligibility | First order delivered and not cancelled; customer has exactly one delivered order at the moment of assignment |
| Exclusions after assignment | None. Cancellations, refunds and undelivered second orders stay in, counted as not returned |
| Analysis | Intention to treat: everyone assigned is measured, whether or not the message was delivered or opened |
| Measurement window | 90 days from first delivery for every customer, so cohorts are comparable |
| Recruitment | 13 weeks, or until the sample is reached, whichever is later |

Two details that matter in practice:

- **Blocking by week** stops a seasonal month from landing mostly in one arm. The cohort table
  shows the rate moving between 1.85% and 3.07% by month with no trend, so a month-level imbalance
  of 0.5 points is entirely possible by chance and would swamp the effect.
- **Stratifying on category** matters because the first-order category moves the rate about
  threefold (5.67% for fashion bags and accessories against 1.63% for electronics). Without it, a
  small random imbalance in category mix looks like an effect.

## Sample size and duration

Two-proportion test, two-sided, 5% significance, 80% power, baseline 2.39%. The traffic figure is
the average number of first deliveries per month in the last four complete cohorts in the data
(February to May 2018: 5,645, 6,559, 7,600 and 6,881, so 6,671 a month). A real marketplace would
put its own number there; the arithmetic is the same.

| Detectable lift | New rate | Per arm | Total | Months recruiting | Months to answer |
|---|---|---|---|---|---|
| 15% | 2.75% | 30,546 | 61,093 | 9.2 | 12.2 |
| 20% | 2.87% | 17,569 | 35,139 | 5.3 | 8.3 |
| 25% | 2.99% | 11,492 | 22,983 | 3.4 | 6.4 |
| 30% | 3.11% | 8,151 | 16,303 | 2.4 | 5.4 |

"Months to answer" is recruiting time plus the 90-day window, because the last customer recruited
still needs 90 days to either return or not.

The honest read of that table: **a 2.39% base rate makes this a six-month experiment, not a
six-week one.** A 15% lift is not detectable in a reasonable time at this traffic; a 20% lift takes
about eight months; 25% is the smallest design I would actually propose, at roughly six and a half
months. I would pre-register 25% as the minimum detectable effect, knowing that it is what we can
see rather than what we expect.

90% power instead of 80% needs about 1.34 times the sample, which pushes 25% out to eight months.

If leadership will not hold back half the traffic, a 10% holdout works and is cheaper in lost
revenue, but it needs about 1.6 times the total volume for the same precision, so it is slower.

## What gets measured

**Primary.** 90-day repeat rate: customers who place a second delivered order within 90 days of
their first delivery, divided by everyone randomised. Baseline 2.39%. Recent cohorts run lower
(1.86% in April and May 2018 against 2.39% across the whole eligible base), so the baseline should
be re-fixed on the four weeks before launch and written into the pre-registration.

**Secondary.**

| Metric | Baseline in the data |
|---|---|
| Repeat within 30 days of delivery | 1.85% |
| Repeat within 7 days of delivery | 1.51% |
| Second order placed before the first parcel arrived | 1.32% |
| Goods value of a second order | R$122.89 average, against R$123.17 on a first order |

**Guardrails**, because a message that lifts repeat orders while annoying customers is not a win:

| Guardrail | Baseline in the data |
|---|---|
| Cancelled plus unavailable orders | 1.24% of 99,441 |
| Late against the promised date | 6.77% |
| Average review score | 4.09 (late 2.27, on time 4.29) |
| Unsubscribe and complaint rate | not in this dataset, must be instrumented before launch |
| Refund rate and reason | not in this dataset |

Stopping rule: if any guardrail moves by more than its pre-set limit at the interim check (a
0.5-point rise in unsubscribes, or a 0.05 drop in review score), stop and read the result before
continuing.

## Decision rule, written before the data arrives

- **Ship** if the 90-day repeat rate rises by at least 25% relative (2.39% to 2.99%) with p < 0.05
  two-sided, and no guardrail breaches its limit.
- **Stop** if the point estimate is below a 5% lift once the full sample is in. The program costs
  money and attention; a null result at this precision is a real answer.
- **Inconclusive** means the confidence interval contains both 0% and 25%. In that case the next
  move is a second wave at a larger sample or a narrower audience, not a re-run of the same test.

## What this cannot do, and what I would say about it in an interview

- **I did not run it.** There is no result here, only a design. The effect size is unknown.
- **There is no cost data.** So there is no ROI, no cost per incremental order, and no payback
  period. With 6,671 first deliveries a month, a 25% lift on 2.39% is about 40 extra repeat
  customers a month; at R$260 of goods per repeat customer over the period that is roughly R$10k a
  month of extra goods volume, before the cost of the message. That is an order of magnitude, not
  a business case.
- **The ceiling is low.** Even a 30% lift on both touchpoints is +0.72 points, from 2.39% to 3.11%.
  A team expecting retention to double will be disappointed, and the design should say so before
  the test starts rather than after.
- **Contamination is possible.** Customers can hold more than one account and the data has no
  device or payment fingerprint, so some control customers will receive the program. That biases
  the measured effect towards zero, which makes a positive result conservative and a null result
  less conclusive.
- **The dataset's traffic is not the company's.** Every sample size here scales with the monthly
  number of first deliveries; at 60,000 a month the 25% design finishes in weeks, not months.

The one thing this design gets right regardless of scale: the baseline is measured rather than
assumed, the window starts at delivery rather than at the order, the control is a clean holdout,
and the decision rule is fixed before the data arrives.
