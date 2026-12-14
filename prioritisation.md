# Prioritisation

MoSCoW, with the reason for each call. The order inside each band is the order I would do them in.

## Must

| Item | Why it is a must |
|---|---|
| One definition of a repeat customer, and the 90-day rate measured from delivery (stories 1 and 2) | Without it every other number is arguable, and the raw repeat rate genuinely misleads: it falls away for the last month in the data purely because those customers had no time to return. Nothing else can be measured until this exists. |
| The timing window (story 3) | It is the input to the intervention I am recommending, and it changed the answer: measured from delivery, two thirds of the 90-day returning happens in the first week. It is also cheap, one query against data we already have. |

## Should

| Item | Why |
|---|---|
| Repeat rate by first-order category (story 4) | This is the strongest signal in the data, a spread of about three and a half times between the best and worst category. It decides where a first test should run, so it should exist before the test is designed. |
| A reason recorded when a customer does not return (story 5) | The honest gap in this whole pack is that nobody knows why. It is a process and product change rather than an analysis, which is why it is a should and not a must: it costs engineering time and it pays back in the next quarter, not this one. |
| The checkout prompt for the pre-delivery group (story 7) | 1,086 customers, 38.8% of everyone who repeats, buy again before their first parcel arrives, and 61.3% of them buy the same category. A post-delivery message cannot reach them. It sits behind the nudge only because it needs checkout engineering and its own test, not because it is worth less. |

## Could

| Item | Why it is not higher |
|---|---|
| Repeat rate by state or region | I ran it and it barely moves, 2.7% to 3.3% across the ten largest states. Interesting that it is flat, not useful for a decision. |
| A reorder entry point on the account page | Plausible and probably useful, but there is nothing in this data that tests it, and the 45.9% of second orders that share a category with the first is a hint rather than evidence. The checkout prompt in story 7 is the version of this idea that the data actually supports, so it goes first. |

## Won't, this round

| Item | Why not |
|---|---|
| A churn or next-purchase prediction model | With a 3% base there are very few positive examples to learn from, and even a good model would only rank customers. The question here is what to do, and a ranking does not answer it. It also invites the team to spend months before anything ships. |
| Rebuilding the post-purchase journey end to end | Far too big for the evidence. The diagram shows the gap; it does not justify a redesign. |

## Impact against effort, in one paragraph

The two musts are hours of work and unblock everything, so they go first, and the timing one has
already paid for itself by moving the nudge from day 25-30 to day 7. The category view is also
hours and it decides where a test runs, so it comes next. The reason field and the checkout
prompt are the only items here that need engineering: the reason field pays back in the next
quarter, and the checkout prompt addresses the largest single group the data found. The coulds
are cheap but do not change a decision today, and the won't is the one that would consume the
most effort for the least certainty.
