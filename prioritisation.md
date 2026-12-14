# Prioritisation

MoSCoW, with the reason for each call. The order inside each band is the order I
would do them in.

## Must

| Item | Why it is a must |
|---|---|
| One definition of a repeat customer, and the 90-day comparable rate (stories 1 and 2) | Without it every other number is arguable, and the raw repeat rate genuinely misleads: it falls to 0.55% for the last month in the data purely because those customers had no time to return. Nothing else can be measured until this exists. |
| The timing window (story 3) | It is the input to the only intervention I am recommending. It is also cheap: one query against data we already have. |

## Should

| Item | Why |
|---|---|
| Repeat rate by first-order category (story 4) | This is the strongest signal in the data, a spread of about three and a half times between the best and worst category. It decides where a first test should run, so it should exist before the test is designed. |
| A reason recorded when a customer does not return (story 5) | The honest gap in this whole pack is that nobody knows why. It is a process and product change rather than an analysis, which is why it is a should and not a must: it costs engineering time and it pays back in the next quarter, not this one. |

## Could

| Item | Why it is not higher |
|---|---|
| Repeat rate by state or region | I ran it and it barely moves, 2.67% to 3.28% across the ten largest states. Interesting that it is flat, not useful for a decision. |
| A reorder entry point on the order confirmation and account page | Plausible and probably useful, but there is nothing in this data that tests it, and 45.9% of second orders are in the same category as the first, which is a hint rather than evidence. It would need its own test. |

## Won't, this round

| Item | Why not |
|---|---|
| A churn or next-purchase prediction model | With a 3% base there are very few positive examples to learn from, and even a good model would only rank customers. The question here is what to do, and a ranking does not answer it. It also invites the team to spend months before anything ships. |
| Rebuilding the post-purchase journey end to end | Far too big for the evidence. The diagram shows the gap; it does not justify a redesign. |

## Impact against effort, in one paragraph

The two musts are hours of work and unblock everything, so they go first. The
category view is also hours and it decides where a test runs, so it comes next. The
reason field is the only item here that needs engineering, and it is worth it
because it is the only way this pack gets better next time. The coulds are cheap
but do not change a decision today, and the won't is the one that would consume the
most effort for the least certainty.
