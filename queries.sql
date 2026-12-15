-- Every number in the README comes from one of these queries.
-- analysis.py splits this file on the "-- name:" lines, runs each block in
-- DuckDB and prints the result.
--
-- Tables available to these queries, all built by analysis.py:
--   orders_clean    one row per delivered order, with its dates and lateness
--   items_cat       one row per order: the category of its most expensive item
--   reviews_clean   one row per order: the review score, duplicates removed
--   customers_seq   one row per customer: first order, first delivery, second order

-- name: overall
-- The headline. A repeat customer is one with two or more delivered orders.
SELECT
  count(*) AS customers,
  sum(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
  round(100.0 * avg(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END), 2) AS repeat_rate_pct,
  sum(CASE WHEN n_orders = 1 THEN 1 ELSE 0 END) AS one_order_customers
FROM customers_seq;

-- name: repeat_timing
-- Days run from the day the first order was delivered to the day the second
-- order was placed. Measured from the order date instead, the median is 29
-- days, but a customer cannot be nudged before the parcel arrives, so this is
-- the version a message can be planned around.
SELECT
  count(*) AS repeat_customers,
  round(median(gap_days), 0) AS median_days,
  round(100.0 * avg(CASE WHEN gap_days <= 30 THEN 1 ELSE 0 END), 1) AS within_30_pct,
  round(100.0 * avg(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END), 1) AS within_90_pct,
  round(100.0 * avg(CASE WHEN gap_days <= 180 THEN 1 ELSE 0 END), 1) AS within_180_pct,
  count(*) FILTER (WHERE gap_days <= 0) AS ordered_again_before_or_on_delivery,
  round(100.0 * avg(CASE WHEN gap_days <= 0 THEN 1 ELSE 0 END), 1) AS before_or_on_pct,
  count(*) FILTER (WHERE gap_days < 0) AS before_delivery,
  count(*) FILTER (WHERE gap_days > 0) AS waited_for_delivery,
  round(median(gap_days) FILTER (WHERE gap_days > 0), 0) AS median_days_if_waited,
  round(quantile_cont(gap_days, 0.25) FILTER (WHERE gap_days > 0), 0) AS p25_days_if_waited
FROM customers_seq
WHERE second_order_at IS NOT NULL AND first_delivered_at IS NOT NULL;

-- name: gap_bands
-- Where the second order lands, as a share of all repeat customers. The first
-- two bands are the customers a post-delivery message cannot reach.
SELECT
  CASE
    WHEN gap_days < 0 THEN '1. before delivery'
    WHEN gap_days = 0 THEN '2. on delivery day'
    WHEN gap_days <= 7 THEN '3. 1-7 days after'
    WHEN gap_days <= 14 THEN '4. 8-14 days after'
    WHEN gap_days <= 21 THEN '5. 15-21 days after'
    WHEN gap_days <= 30 THEN '6. 22-30 days after'
    WHEN gap_days <= 60 THEN '7. 31-60 days after'
    WHEN gap_days <= 90 THEN '8. 61-90 days after'
    ELSE '9. over 90 days after'
  END AS band,
  count(*) AS repeat_customers,
  round(100.0 * count(*) / sum(count(*)) OVER (), 1) AS pct_of_repeat_customers
FROM customers_seq
WHERE second_order_at IS NOT NULL AND first_delivered_at IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- name: cumulative_by_day
-- The cumulative share of eligible customers who have placed a second order by
-- a given number of days after their first delivery. This is the curve the
-- day-7 recommendation comes from.
SELECT
  day,
  returned,
  round(100.0 * returned / eligible, 2) AS pct_of_eligible
FROM (
  SELECT d AS day,
    (SELECT count(*) FROM customers_seq WHERE first_delivered_at IS NOT NULL
       AND first_delivered_at::DATE <= DATE '2018-06-03' AND gap_days <= d) AS returned,
    (SELECT count(*) FROM customers_seq WHERE first_delivered_at IS NOT NULL
       AND first_delivered_at::DATE <= DATE '2018-06-03') AS eligible
  FROM (SELECT unnest([7, 14, 21, 30, 60, 90]) AS d)
)
ORDER BY day;

-- name: cohorts_90d
-- 90-day repeat rate by the month the first order was delivered. Only cohorts
-- with a full 90 days inside the data, and at least 500 customers, so a thin
-- month cannot look like a trend. This is the answer to "is retention getting
-- worse?": it is flat.
SELECT
  date_trunc('month', first_delivered_at)::DATE AS cohort,
  count(*) AS customers,
  sum(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END) AS returned,
  round(100.0 * avg(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END), 2) AS rate_pct
FROM customers_seq
WHERE first_delivered_at IS NOT NULL AND first_delivered_at::DATE <= DATE '2018-06-03'
GROUP BY 1
HAVING count(*) >= 500
ORDER BY 1;

-- name: cohort_summary
-- The range across those cohorts, which is the number quoted in the README.
SELECT
  count(*) AS cohorts,
  min(rate_pct) AS lowest_pct,
  max(rate_pct) AS highest_pct,
  round(100.0 * sum(returned) / sum(customers), 2) AS all_cohorts_pct
FROM (
  SELECT
    count(*) AS customers,
    sum(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END) AS returned,
    round(100.0 * avg(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END), 2) AS rate_pct
  FROM customers_seq
  WHERE first_delivered_at IS NOT NULL AND first_delivered_at::DATE <= DATE '2018-06-03'
  GROUP BY date_trunc('month', first_delivered_at)
  HAVING count(*) >= 500
);

-- name: eligible
-- The eligible cohort: first delivery on or before 3 June 2018, so a full
-- 90-day window exists inside the data. This is the rate to manage on, because
-- it can be compared month to month.
SELECT
  count(*) AS eligible_customers,
  sum(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END) AS returned_within_90,
  round(100.0 * avg(CASE WHEN gap_days <= 90 THEN 1 ELSE 0 END), 2) AS rate_pct
FROM customers_seq
WHERE first_delivered_at IS NOT NULL AND first_delivered_at::DATE <= DATE '2018-06-03';

-- name: raw_rate_last_month
-- Why the raw repeat rate cannot be used month to month: in the last month of
-- the data these customers have had days, not months, to come back.
SELECT
  date_trunc('month', first_order_at)::DATE AS month,
  count(*) AS customers,
  round(100.0 * avg(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END), 2) AS raw_repeat_pct
FROM customers_seq
WHERE first_order_at >= DATE '2018-08-01'
GROUP BY 1
ORDER BY 1;

-- name: by_first_delivery
-- Does a late first delivery explain the drop-off? It moves the rate by about
-- half a point, which is real and far too small to explain 3%.
SELECT
  CASE WHEN first_late THEN 'first order arrived late' ELSE 'first order arrived on time' END AS first_delivery,
  count(*) AS customers,
  sum(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
  round(100.0 * avg(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END), 2) AS repeat_rate_pct
FROM customers_seq
WHERE first_late IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- name: by_first_review
-- Same question for the first review score. A one-star first order returns at
-- 2.84%, a five-star one at 3.13%: the direction is right, the size is not.
SELECT
  first_review AS first_review_score,
  count(*) AS customers,
  round(100.0 * avg(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END), 2) AS repeat_rate_pct
FROM customers_seq
WHERE first_review IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- name: by_first_category
-- The category of the first order is the only cut that moves the rate
-- materially. Categories with fewer than 1,500 first-time buyers are left out
-- because a thin category cannot support a conclusion either way.
SELECT
  first_category AS category,
  count(*) AS customers,
  sum(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
  round(100.0 * avg(CASE WHEN n_orders > 1 THEN 1 ELSE 0 END), 2) AS repeat_rate_pct
FROM customers_seq
WHERE first_category IS NOT NULL
GROUP BY 1
HAVING count(*) >= 1500
ORDER BY repeat_rate_pct DESC;

-- name: same_category_second_order
-- Does the second order repeat the first one? Among customers who ordered
-- again before delivery, 61.3% stay in the same category; among those who
-- waited for the parcel, 36.1%. The first group is completing a basket, not
-- being won back.
SELECT
  CASE WHEN gap_days <= 0 THEN 'ordered again before or on delivery day'
       ELSE 'ordered again after delivery' END AS group_name,
  count(*) AS customers,
  sum(CASE WHEN second_category = first_category THEN 1 ELSE 0 END) AS same_category,
  round(100.0 * avg(CASE WHEN second_category = first_category THEN 1 ELSE 0 END), 1) AS same_category_pct
FROM customers_seq
WHERE second_category IS NOT NULL AND first_category IS NOT NULL
GROUP BY 1
ORDER BY 1 DESC;

-- name: value_per_customer
-- What a repeat customer is worth, in goods value only. There is no cost,
-- margin or acquisition spend in this dataset, so this is not profit.
SELECT
  CASE WHEN n_orders > 1 THEN 'repeat customer' ELSE 'one order only' END AS group_name,
  count(*) AS customers,
  round(sum(goods_value) / count(*), 0) AS goods_value_per_customer,
  round(sum(goods_value) / sum(n_orders), 2) AS goods_value_per_order,
  round(100.0 * sum(goods_value) / sum(sum(goods_value)) OVER (), 1) AS pct_of_goods_value
FROM customers_seq
GROUP BY 1
ORDER BY 1 DESC;

-- name: first_vs_later_order_value
-- Repeat customers do not spend more per order. They order more often: the
-- average first order is R$123.17 of goods and the average later order
-- R$122.89, measured across the 2,801 repeat customers only.
SELECT
  round(avg(goods_value) FILTER (WHERE rn = 1), 2) AS avg_first_order_value,
  round(avg(goods_value) FILTER (WHERE rn > 1), 2) AS avg_later_order_value,
  count(*) FILTER (WHERE rn = 1) AS first_orders,
  count(*) FILTER (WHERE rn > 1) AS later_orders
FROM (
  SELECT o.customer_unique_id, i.goods_value,
         row_number() OVER (PARTITION BY o.customer_unique_id
                            ORDER BY o.purchased_at, o.order_id) AS rn,
         count(*) OVER (PARTITION BY o.customer_unique_id) AS n
  FROM orders_clean o JOIN items_cat i USING (order_id)
)
WHERE n > 1;
