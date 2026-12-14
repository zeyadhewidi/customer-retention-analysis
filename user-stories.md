# User stories

Six, because more than that would be a wish list rather than a plan. Each one has
acceptance criteria that could be checked by someone else, and the first two have
to happen before the rest mean anything.

---

### 1. A repeat rate I can compare month to month

**As a** marketplace operations lead
**I want** the repeat rate reported on a basis that can be compared across months
**so that** a rise or fall is a real change and not the effect of customers who
have not had time to come back yet.

Acceptance criteria

- The reported figure is the share of customers who placed a second delivered
  order within 90 days of their first.
- Only customers whose first order is at least 90 days old are in the denominator.
- The definition of a repeat customer is written down and matches the one in the
  problem statement: two or more delivered orders, counted by
  `customer_unique_id`.
- The figure is shown with the cohort size, so a thin month is obvious.

---

### 2. One definition, used everywhere

**As a** data analyst
**I want** a single written definition of a repeat customer
**so that** finance, marketing and I do not publish three different repeat rates
in the same week.

Acceptance criteria

- One definition document, one line of ownership, and a link from any report that
  quotes the number.
- It states that the person is `customer_unique_id` and explains why the per-order
  `customer_id` is wrong for this.
- It states that only delivered orders count, and that this makes the rate a
  floor.

---

### 3. The window that a second-purchase message should aim at

**As a** lifecycle marketing manager
**I want** to know when returning customers usually place their second order
**so that** a nudge goes out when it can still work, not weeks after the moment
has passed.

Acceptance criteria

- Median days from first to second order, reported as 29 days.
- The share of second orders arriving within 30, 90 and 180 days, reported as
  50.6%, 68.1% and 82.9%.
- The story says plainly that this is the behaviour of customers who came back,
  and cannot say when the ones who did not would have.

---

### 4. Which categories already produce repeat buyers

**As a** category manager
**I want** to see the repeat rate of customers whose first order was in my category
**so that** the first test runs where the behaviour already exists rather than
where we hope it does.

Acceptance criteria

- Repeat rate by category of the first order, for every category with at least
  1,500 first-time buyers.
- The list is sorted, and the top and bottom are named: fashion bags and
  accessories at 5.67%, electronics at 1.63%.
- A note says the category is the one attached to the most expensive item in the
  first order, so a mixed order gets one label.

---

### 5. Stop guessing why people leave

**As a** customer service lead
**I want** a reason recorded when a customer does not come back
**so that** the next version of this analysis is not inference from behaviour.

Acceptance criteria

- One optional field, with a short fixed list of reasons and a "prefer not to say"
  option, offered at one defined point in the post-purchase journey.
- No free text required from the customer.
- A monthly count by reason, so the shape of the answer is visible even at low
  volumes.
- Nothing in the field is used to contact the customer without their agreement.

---

### 6. Test whether a bad first delivery is the explanation

**As a** customer service lead
**I want** the repeat rate split by how the first order went
**so that** we do not spend on delivery fixes expecting a retention effect that is
not there.

Acceptance criteria

- Repeat rate by review score on the first order, and by whether that order
  arrived late.
- The result is reported with its size, not just its direction: 2.84% after a
  one-star first order against 3.13% after a five-star one, and 2.52% after a late
  delivery against 3.04% on time.
- The story says this does not prove delivery is irrelevant to retention, only
  that it is not large enough on its own to explain a 3% rate.
