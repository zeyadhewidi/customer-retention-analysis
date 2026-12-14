# Why only 3 in 100 customers come back

I took a public dataset of two years of orders from a Brazilian marketplace
(Olist) and asked one question: **why do so few customers place a second order,
and what would a team actually do about it?**

3.00% of the 93,350 customers in the data placed a second delivered order. 97%
placed exactly one and never came back. That is the whole problem, and it is not
a small one: the business pays to acquire every one of those customers and then
earns from them once.

## What I found

- **The window is short.** Half of the customers who do return are back within 29
  days, 68% within 90 days. If nothing has happened by day 90 it usually never
  does.
- **It is not getting worse, it is flat.** Measured properly, on cohorts with a
  full 90 days to return, the rate moves between 1.6% and 3.6% across eighteen
  months with no direction. That matters, because the raw number looks like it is
  collapsing, and it is not.
- **A bad first experience does not explain it.** Customers whose first order got
  one star return at 2.84%, those who got five stars at 3.13%. A late first
  delivery is 2.52% against 3.04% on time. Real, but small next to the size of the
  problem.
- **What does separate them is what they bought first.** First order in fashion
  bags and accessories: 5.67% return. First order in electronics: 1.63%. The
  category of the first order moves the rate about threefold.
- **Repeat customers are worth having.** They are 3% of the base and 5.5% of the
  goods value, about R$260 each against R$138 for a one-off customer. Not because
  they spend more per order (R$122.46 on a first order against R$123.52 later),
  but because they order more often.

## The journey as it runs today

![Post-purchase journey as it is today](process/post-purchase-as-is.svg)

The gap in the middle is the thing this pack is about: nothing planned happens
between delivery and the next order.

## What I would do next

Put a second-purchase nudge at day 25 to 30, starting with the three categories
that already produce repeat buyers, and measure it with the 90-day repeat rate on
eligible cohorts rather than the raw repeat rate. Then start recording a reason
when a customer does not return, because right now nobody knows why and every
answer above is inference from behaviour.

The full reasoning, with what would change my mind, is in
[recommendation.md](recommendation.md).

## What is in here

| File | What it is |
|---|---|
| [problem-statement.md](problem-statement.md) | the question, why it matters, what is in and out of scope |
| [process/post-purchase-as-is.svg](process/post-purchase-as-is.svg) | the journey as it runs today, and where nothing happens |
| [stakeholders.md](stakeholders.md) | who cares about this and what each of them needs |
| [user-stories.md](user-stories.md) | six stories with acceptance criteria |
| [prioritisation.md](prioritisation.md) | MoSCoW, with the reason for each call |
| [recommendation.md](recommendation.md) | the recommendation and the evidence behind it |
| [workings/repeat-purchase-workings.xlsx](workings/repeat-purchase-workings.xlsx) | every number in this pack, with live formulas |

## Two things worth knowing before you read the numbers

The dataset cannot tell me why a customer left. There is no cancellation reason,
no marketing contact, no survey and no returns data, so the reasons below are read
from behaviour and should be treated as hypotheses.

I chose a 90-day window and cut the last three months of cohorts out of the trend
to get there. That is a decision I made without complete information: a 90-day cut
throws away recent customers who might still return, but without it the recent
cohorts look far worse than they are. I would revisit the cut if we had a year
more data.

One idea I started and dropped: RFM segmentation. With 97% of customers on a
single order, the frequency dimension is 1 for almost everybody and the segments
just restated recency.
