# The problem

## The question

Why do so few customers place a second order, and what could a marketplace team
do about it?

## Why it matters

93,350 customers placed at least one delivered order in the data. 2,801 of them
placed a second one. That is a repeat rate of 3.00%, and 97% of the base is a
single order.

Two things make that expensive rather than just disappointing:

1. **Every customer was paid for once and earned from once.** Whatever it costs to
   bring a customer in, the return on it depends on them coming back. At 3% almost
   nobody does.
2. **The customers who do come back are worth roughly twice as much.** Repeat
   customers are 3% of the base but 5.5% of the goods value in the data, about
   R$260 each against R$138 for a one-off customer.

So the question is not academic. Either the business finds a way to get a second
order, or it accepts that growth has to come from new customers at full
acquisition cost, every month.

## What I am measuring

- **Repeat customer:** a `customer_unique_id` with two or more delivered orders.
  The unique id is the person. The per-order `customer_id` would make every
  customer look like a one-off.
- **Repeat rate:** repeat customers divided by all customers, 3.00% here.
- **90-day repeat rate:** the share of customers who placed a second delivered
  order within 90 days of their first. This is the number I would manage on,
  because it can be compared across months. The raw repeat rate cannot: a customer
  who first ordered last week has had no chance to come back yet.
- **Eligible cohort:** customers whose first order was on or before 3 June 2018,
  so that a full 90-day window exists inside the data. 75,701 customers qualify.

## In scope

- Delivered orders, September 2016 to August 2018.
- What the first order looked like: category, value, whether it arrived late, what
  review it got.
- How long it takes a returning customer to come back.
- Whether the rate is changing over time.

## Out of scope

- Anything to do with how customers are acquired, or what they cost to acquire.
  The dataset has no marketing, spend or channel data.
- Returns, refunds and cancellations as a reason to leave. They are in the data as
  statuses but there is no reason recorded against them.
- Price and promotion effects. There are no list prices or discount fields.
- Payment behaviour beyond the method used.

## What the data cannot answer

Why an individual customer did not come back. There is no cancellation reason, no
survey, no support conversation and no marketing contact in this dataset, so every
explanation in this pack is read from behaviour and should be treated as a
hypothesis, not a finding.

## What success would look like

A repeat rate that can be tracked month to month without the number moving for
arithmetic reasons, and one intervention running against a control group, aimed at
the window and the categories where the data says a second order is most likely.
