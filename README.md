# Why only 3 in 100 customers come back

> **What this replaces.** The first version of this pack measured the repeat window from the
> order date and proposed a message at day 25 to 30. Those figures are withdrawn. What this pack
> says instead:
>
> - The repeat window runs from **first delivery**, not first order: median **18 days**, was 29.
> - 90-day repeat rate **2.39%** on **73,374** eligible customers, was 2.27% on 75,701.
> - The recommendation is a nudge at **day 7** after delivery, in a window of day 5 to 10. The
>   earlier **day 25 to 30 proposal is withdrawn**.
> - **Seven** user stories, not six.

## Executive summary

3.00% of the 93,350 customers in this dataset placed a second delivered order. 2,801 people
out of 93,350 came back, and 97% placed exactly one order and never returned. The business
paid to acquire every one of them and earned from them once.

Measured from the day the first parcel actually arrived, the median customer who returns does
so **18 days later**. 55.3% of second orders arrive within 30 days of that delivery and 70.4%
within 90, so whatever brings a customer back is already happening in the first month.

The finding that changed the plan: **38.8% of the customers who came back had already placed
their second order on or before the day their first order was delivered.** 1,043 of them
ordered again before the parcel arrived at all. A message sent after delivery cannot reach
those customers, and any retention plan that assumes the post-delivery window is the only one
is measuring a smaller prize than it thinks.

Two more things worth knowing before the numbers:

- **A bad first experience does not explain the drop-off.** Customers whose first order arrived
  late returned at 2.52%, against 3.04% when it arrived on time. Customers who gave their first
  order one star returned at 2.84%, against 3.13% for five stars. Those gaps are real and small
  next to a 3% rate.
- **What does separate customers is what they bought first.** First order in fashion bags and
  accessories: 5.67% return. First order in electronics: 1.63%. The category of the first order
  moves the rate about three and a half times.

The recommendation is therefore not "fix delivery" and not "send more email". It is one nudge
at day 7 after delivery, aimed at the categories where repeat buying already happens, measured
on the 90-day rate rather than the raw one; plus a checkout prompt for the second-item behaviour
that already happens before delivery; plus a recorded reason when a customer does not come back.

## What I found

### The window is short, and it starts when the parcel arrives

![Days from first delivery to the second order](charts/gap-distribution.png)

37.2% of repeat customers ordered again before the first parcel arrived, and 1.5% on the day it
arrived. For the 1,715 who waited, the second order comes much later: the median for that group
alone is 85 days, with a quarter inside 28 days.

![Share who have placed a second order, by day](charts/cumulative-repeat.png)

On the population that could have returned inside 90 days, 73,374 customers, the curve is steep
at the start and then flattens: 1.51% have ordered again by day 7 after delivery, 1.85% by day
30, and 2.39% by day 90. Two thirds of the 90-day total has already happened in the first week.

### It is flat, not collapsing

![90-day repeat rate by first-delivery cohort](charts/cohort-trend.png)

Measured on cohorts with a full 90 days to return, the rate moves between 1.85% and 3.07% across
sixteen months with no direction. That matters because the raw number looks like it is
collapsing, and it is not: the raw rate for the last month in the data is far lower purely
because those customers have had days rather than months to come back.

### A bad first experience does not explain it

| First order went | Customers | Repeat rate |
|---|---|---|
| one star review | 9,081 | 2.84% |
| three stars | 7,669 | 2.96% |
| five stars | 54,793 | 3.13% |
| arrived late | 6,355 | 2.52% |
| arrived on time | 86,995 | 3.04% |

A late first delivery is associated with a repeat rate about half a point lower, and a one-star
first order with a rate a third of a point below a five-star one. Those are real gaps and I would
not dismiss them. But customers whose first order went perfectly still only come back 3.13% of
the time. Delivery quality cannot explain a 3% rate, and a delivery programme sold as a
retention fix would not deliver one.

### What does separate them is the category of the first order

![Repeat rate by category of the first order](charts/category-repeat.png)

| Category of first order | First-time buyers | Repeat rate |
|---|---|---|
| fashion bags and accessories | 1,693 | 5.67% |
| furniture and decor | 5,900 | 4.61% |
| bed bath and table | 8,737 | 4.43% |
| sports and leisure | 7,196 | 3.79% |
| health and beauty | 8,359 | 2.74% |
| watches and gifts | 5,317 | 2.11% |
| auto | 3,703 | 2.00% |
| electronics | 2,459 | 1.63% |

The spread is about three and a half times between the top and the bottom. I do not know why
fashion accessories return at 5.67% and electronics at 1.63%, and I would rather start a test
where the behaviour already exists than try to explain it first. It is also possible that this is
a property of the customer rather than the category, which the test would start to show.

### Repeat customers are worth having

They are 3% of the base and 5.5% of the goods value, about R$260 each against R$138 for a
one-off customer. Not because they spend more per order, R$123.17 of goods on a first order against
R$122.89 on a later one, but because they order more often.

## The journey as it runs today

![Post-purchase journey as it is today](process/post-purchase-as-is.svg)

The gap in the middle is the thing this pack is about: nothing planned happens between delivery
and the next order. The 38.8% who order again before delivery are not in that gap at all, which
is the part I had wrong in the first version of this analysis.

## What I would do

1. **One second-purchase nudge at day 7 after delivery, in a window of day 5 to 10**, in the
   three categories that already produce repeat buyers, with a control group and the 90-day
   repeat rate as the measure. Day 7 is where the curve is steepest and it arrives before the
   customer's decision rather than after it. The day 25 to 30 timing I proposed in the first
   version is withdrawn: measured from the delivery date it arrives after most of the returning
   has already happened.
2. **A second-item prompt at checkout**, aimed at the 37.2% who order again before the first
   parcel arrives. That behaviour is not a retention win to be nudged later, it is a basket
   decision happening now, and it needs its own test rather than the same message.
3. **Record a reason when a customer does not come back.** Right now nobody knows why, and every
   explanation above is inference from behaviour.

The full reasoning, with what would change my mind, is in [recommendation.md](recommendation.md).
How I would test it - arms, sample size, duration and the decision rule - is in
[experiment-design.md](experiment-design.md).

## How the numbers are measured

- **Customer:** `customer_unique_id`, the person. `customer_id` is created per order, so counting
  that would say every customer ordered exactly once.
- **Repeat customer:** two or more delivered orders. 2,801 of 93,350.
- **Timing:** days from the **day the first order was delivered** to the **day the second order
  was placed**. Delivery takes a median of 10 days, so this is about eleven days shorter than
  measuring from the order date, and it is the only version that matches when a message can
  arrive.
- **90-day repeat rate:** the share of customers who placed a second order within 90 days of
  their first delivery. This is the number I would manage on, because it can be compared across
  months. The raw repeat rate cannot: a customer who first ordered last week has had no chance
  to come back.
- **Eligible cohort:** customers whose first order was delivered on or before 3 June 2018, so a
  full 90-day window exists inside the data. 73,374 customers qualify, of whom 1,755 returned
  inside 90 days, 2.39%.

**This changed from the first version of the analysis.** I originally measured from the order
date and got a 29-day median and a 2.27% rate. Both were arithmetically right and both were the
wrong thing to plan a message around, because a customer cannot be nudged before the parcel
arrives. The delivery-anchored version is the one in every number on this page.

## What this cannot tell you

- **Why a customer left.** There is no cancellation reason, no survey, no support conversation
  and no marketing contact in this dataset. Every explanation here is read from behaviour and
  should be treated as a hypothesis.
- **Whether a nudge would work.** Nothing in this data tests an intervention. The recommendation
  is a test design, not a result.
- **Whether the category effect is a value effect.** Cheap first orders may behave differently
  from expensive ones, and I did not test that. It is the first thing I would check before
  choosing categories for a test.
- **Whether a single seller drives the repeat rate.** The dataset has seller ids and I did not cut
  the repeat rate by seller, which is a real gap.
- **Anything about acquisition cost.** There is no spend, channel or campaign data, so "worth
  having" here means goods value per customer, not profit.
- **Anything current.** The data ends in August 2018.

One decision I made without complete information: I cut the last months of cohorts out of the
trend so that every cohort has a full 90 days. That throws away recent customers who might still
return, but without it the recent months look far worse than they are. I would revisit the cut
with a year more data.

## What is in here

| File | What it is |
|---|---|
| [problem-statement.md](problem-statement.md) | the question, why it matters, what is in and out of scope |
| [process/post-purchase-as-is.svg](process/post-purchase-as-is.svg) | the journey as it runs today, and where nothing happens |
| [stakeholders.md](stakeholders.md) | who cares about this and what each of them needs |
| [user-stories.md](user-stories.md) | seven stories with acceptance criteria |
| [prioritisation.md](prioritisation.md) | MoSCoW, with the reason for each call |
| [recommendation.md](recommendation.md) | the recommendation and the evidence behind it |
| [experiment-design.md](experiment-design.md) | the test design: control group, sample size, duration, metrics |
| [workings/repeat-purchase-workings.xlsx](workings/repeat-purchase-workings.xlsx) | every number in this pack, with live formulas |
| [analysis.py](analysis.py) | downloads the data, builds the tables, runs the queries, writes the charts |
| [queries.sql](queries.sql) | every number on this page, as one named query each |
| [charts/](charts) | the four charts on this page, generated by analysis.py |

## Running it

```
pip install -r requirements.txt
python analysis.py
```

`analysis.py` downloads the six CSVs it needs into `data/raw/` if they are not there, checks every
row count against the published dataset, loads them into DuckDB, runs the queries in `queries.sql`,
prints each result, and writes the four charts into `charts/` and the full metric table into
`outputs/summary.md`. Under a minute end to end.

Two definitions in the code are worth reading before the numbers:

- **First order** is the earliest delivered order per `customer_unique_id`, with ties broken by
  `order_id` so a rerun cannot change the answer.
- **Review score** for an order with more than one review row is the customer's last word, by
  `review_answer_timestamp`. 547 orders have more than one review.

## Two things worth knowing before you read the numbers

The dataset cannot tell me why a customer left, so the reasons above are read from behaviour and
should be treated as hypotheses, not findings.

One idea I started and dropped: RFM segmentation. With 97% of customers on a single order, the
frequency dimension is 1 for almost everybody and the segments just restated recency.
