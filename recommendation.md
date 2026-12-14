# Recommendation

## What I would do

**Three things, all small, all measurable.**

1. **One second-purchase nudge at day 7 after the first delivery**, inside a window of day 5 to
   10, in the three categories that already produce repeat buyers, with a control group and the
   90-day repeat rate as the measure.
2. **A second-item prompt at checkout**, for the customers who order again before their first
   parcel arrives. That is 37.2% of everyone who ever repeats, and a post-delivery message
   cannot reach them.
3. **Record a reason when a customer does not come back.** One optional field, one fixed list.

## Why that, and not something bigger

### The window is short, and it starts when the parcel arrives

Timing is measured from the day the first order was delivered to the day the second order was
placed. Delivery takes a median of 10 days, so this is about eleven days shorter than measuring
from the order date, and it is the only version that matches when a message can actually arrive.

On the 73,374 customers who had a full 90 days after delivery:

| By day | Share who have placed a second order |
|---|---|
| 7 | 1.51% |
| 14 | 1.63% |
| 21 | 1.74% |
| 30 | 1.85% |
| 60 | 2.16% |
| 90 | 2.39% |

Two thirds of the 90-day total has already happened by day 7. Each later fortnight adds about a
tenth of a point. A message at day 25 to 30, which is what I proposed before measuring this way,
arrives after most of the returning has already happened. Day 7 with a window to day 10 is where
the curve is steepest and still steep enough to be worth testing.

### More than a third of repeat customers never wait for the parcel

| When the second order came | Repeat customers | Share |
|---|---|---|
| before the first delivery | 1,043 | 37.2% |
| on the delivery day | 43 | 1.5% |
| 1 to 7 days after | 172 | 6.1% |
| 8 to 30 days after | 291 | 10.4% |
| 31 to 90 days after | 422 | 15.1% |
| over 90 days after | 830 | 29.6% |

This is the uncomfortable part of the analysis, and it changes the plan rather than decorating
it. For 38.8% of the customers who ever repeat, the second order was already placed before the
parcel landed. They are not waiting for a message; they are buying a second item while the first
one is still in transit, and they buy it in the same category 61.3% of the time, against 36.1%
for the customers who wait. The lever for them is a matching-item prompt at checkout, and it
needs its own test.

For the 1,715 who did wait, the median gap is 85 days, with a quarter inside 28 days. So the
post-delivery nudge is aimed at a smaller group than the headline suggests, and it should be
measured on that group as well as on the whole.

### The categories are where the behaviour already exists

Repeat rate by the category of the first order, for categories with at least 1,500 first-time
buyers:

| Category of first order | First-time buyers | Repeat rate |
|---|---|---|
| fashion bags and accessories | 1,693 | 5.67% |
| furniture and decor | 5,900 | 4.61% |
| bed bath and table | 8,748 | 4.43% |
| sports and leisure | 7,196 | 3.79% |
| health and beauty | 8,359 | 2.74% |
| toys | 3,685 | 2.44% |
| watches and gifts | 5,317 | 2.11% |
| auto | 3,703 | 2.00% |
| cool stuff | 3,472 | 1.84% |
| electronics | 2,459 | 1.63% |

The spread is about three and a half times between the top and the bottom. I do not know why
fashion accessories return at 5.67% and electronics at 1.63%, and I would rather start a test
where the behaviour already exists than try to explain it first. It is also possible that this is
a property of the customer rather than the category, which the test would start to show.

### Delivery is not the explanation, which is the uncomfortable part

| First order went | Customers | Repeat rate |
|---|---|---|
| one star review | 9,081 | 2.84% |
| three stars | 7,669 | 2.96% |
| five stars | 54,793 | 3.13% |
| arrived late | 6,355 | 2.52% |
| arrived on time | 86,995 | 3.04% |

A late first delivery is associated with a repeat rate about half a point lower, and a one-star
first order with a rate only a third of a point below a five-star one. Those are real gaps and I
would not dismiss them. But customers whose first order went perfectly still only come back
3.13% of the time. Delivery quality cannot explain a 3% rate, and a delivery programme sold as a
retention fix would not deliver one.

### The measure has to be the 90-day rate, from delivery

On cohorts with a full 90-day window the rate sits between 1.85% and 3.07% across sixteen months
with no trend. The raw rate for the most recent month in the data is far lower purely because
those customers had days rather than months. If the team manages on the raw number, every recent
month will look like a crisis and nobody will trust the metric.

## How we would know it worked

The measure is the 90-day repeat rate among customers who received the nudge, against a control
group that did not, read on cohorts that have had their full 90 days from delivery.

I am deliberately not putting a target number in this document. The base is 2.39% on the
eligible population, so a lift of a tenth of a point is a 4% relative improvement and a lift of
half a point is a 21% one. Choosing between those is a commercial decision about what the
intervention is worth, not an analytical one, and I would size the test with whoever owns the
number.

## What would change my mind

- **If the reason field came back dominated by delivery or product problems.** Then the lever is
  operations, and the nudge is the wrong first move.
- **If the category spread turned out to be a value effect.** Cheap first orders might simply
  behave differently from expensive ones. I did not test this, and it is the first thing I would
  check before picking categories.
- **If the pre-delivery orders turned out to be duplicate or split orders rather than genuine
  second purchases.** That would shrink the 38.8% and put the post-delivery nudge back at the
  centre of the plan. It is the check I would run first with order-level data I do not have here.
- **If a second order turned out to be driven by a single large seller** rather than by the
  category. The dataset has seller ids and I did not cut the repeat rate by seller.

## What I would need to go further

- A reason for non-return, captured somewhere in the journey.
- Marketing contact data: what was sent, to whom, and when, so a nudge can be compared with what
  already happens.
- A year more orders, so the 90-day cohorts cover a longer period and a test can run long enough
  to read.
