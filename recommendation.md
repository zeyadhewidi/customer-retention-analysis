# Recommendation

## What I would do

**Run one second-purchase intervention, at day 25 to 30 after the first delivery,
in the three categories that already produce repeat buyers, with a control group
and the 90-day repeat rate as the measure.**

And separately, **start recording a reason when a customer does not come back.**

That is it. Two things, both small, both measurable.

## Why that, and not something bigger

### The window is short, so a nudge has a deadline

Of the 2,801 customers who came back, the median return was 29 days after the
first order. 50.6% were back within 30 days and 68.1% within 90. Whatever brings a
customer back is already happening in the first month, which is where a message
belongs.

### The categories are where the behaviour already exists

Repeat rate by the category of the first order, for categories with at least 1,500
first-time buyers:

| Category of first order | First-time buyers | Repeat rate |
|---|---|---|
| fashion bags and accessories | 1,693 | 5.67% |
| furniture and decor | 5,900 | 4.61% |
| bed bath and table | 8,749 | 4.43% |
| sports and leisure | 7,196 | 3.79% |
| health and beauty | 8,359 | 2.74% |
| toys | 3,685 | 2.44% |
| watches and gifts | 5,317 | 2.11% |
| auto | 3,703 | 2.00% |
| cool stuff | 3,472 | 1.84% |
| electronics | 2,459 | 1.63% |

The spread is about three and a half times between the top and the bottom. I do not
know why fashion accessories return at 5.67% and electronics at 1.63%, and I would
rather start a test where the behaviour already exists than try to explain it
first. It is also possible that this is a property of the customer rather than the
category, which the test would start to show.

### Delivery is not the explanation, which is the uncomfortable part

This is where I expected the answer to be, and the data does not support it.

| First order went | Customers | Repeat rate |
|---|---|---|
| one star review | 9,081 | 2.84% |
| three stars | 7,669 | 2.96% |
| five stars | 54,793 | 3.13% |
| arrived late | 6,355 | 2.52% |
| arrived on time | 86,995 | 3.04% |

A late first delivery is associated with a repeat rate about half a point lower,
and a one-star first order with a rate only a third of a point below a five-star
one. Those are real gaps and I would not dismiss them. But customers whose first
order went perfectly still only come back 3.13% of the time. Delivery quality
cannot explain a 3% rate, and a delivery programme sold as a retention fix would
not deliver one.

### The measure has to be the 90-day rate

The raw repeat rate for customers who first ordered in August 2018 is 0.55%. That
is not a collapse, it is arithmetic: they had days, not months, to come back. On
cohorts with a full 90-day window the rate sits between 1.6% and 3.6% across
eighteen months with no trend. If the team manages on the raw number, every recent
month will look like a crisis and nobody will trust the metric.

## How we would know it worked

The measure is the 90-day repeat rate among customers who received the nudge,
against a control group that did not, read on cohorts that have had their full 90
days.

I am deliberately not putting a target number in this document. The base is 2.27%
on the eligible population, so a lift of a tenth of a point is a 4% relative
improvement and a lift of half a point is a 22% one. Choosing between those is a
commercial decision about what the intervention is worth, not an analytical one,
and I would size the test with whoever owns the number.

## What would change my mind

- **If the reason field came back dominated by delivery or product problems.** Then
  the lever is operations, and the nudge is the wrong first move.
- **If the category spread turned out to be a value effect.** Cheap first orders
  might simply behave differently from expensive ones. I did not test this, and it
  is the first thing I would check before picking categories.
- **If a second order turned out to be driven by a single large seller** rather than
  by the category. The dataset has seller ids and I did not cut the repeat rate by
  seller, which is a real gap in this analysis.

## What I would need to go further

- A reason for non-return, captured somewhere in the journey.
- Marketing contact data: what was sent, to whom, and when, so a nudge can be
  compared with what already happens.
- A year more orders, so the 90-day cohorts cover a longer period and a test can
  run long enough to read.
